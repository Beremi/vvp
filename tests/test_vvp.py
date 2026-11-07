"""Testy pomocného balíku vvp (verify, bench, figcheck)."""

import time

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pytest  # noqa: E402

from vvp import __version__  # noqa: E402
from vvp.bench import bench, fit_exponent, scaling  # noqa: E402
from vvp.figcheck import check_figure  # noqa: E402
from vvp.verify import (  # noqa: E402
    assert_close,
    assert_order,
    convergence_table,
    observed_order,
)

H = 0.1 / 2.0 ** np.arange(6)


def test_version_is_set():
    assert isinstance(__version__, str) and __version__


# ---------------------------------------------------------------- verify


@pytest.mark.parametrize("p", [1.0, 2.0, 4.0])
def test_observed_order_exact_power_law(p):
    err = 3.7 * H**p
    assert observed_order(H, err) == pytest.approx(p, abs=1e-12)


def test_observed_order_accepts_lists_and_ignores_zero_errors():
    h = [0.1, 0.05, 0.025, 0.0125]
    err = [1e-2, 2.5e-3, 0.0, 1e-2 / 64]
    assert observed_order(h, err) == pytest.approx(2.0, abs=1e-12)


def test_observed_order_noisy_data_is_close():
    rng = np.random.default_rng(42)
    err = 2.0 * H**2 * (1 + 0.05 * rng.standard_normal(H.size))
    assert observed_order(H, err) == pytest.approx(2.0, abs=0.1)


@pytest.mark.parametrize(
    ("h", "err"),
    [
        ([0.1, 0.05], [1e-2]),  # různé délky
        ([0.1], [1e-2]),  # jeden bod
        ([0.1, -0.05], [1e-2, 1e-3]),  # záporný krok
        ([0.1, 0.05], [1e-2, -1e-3]),  # záporná chyba
        ([0.1, 0.05], [1e-2, np.nan]),  # NaN
        ([0.1, 0.05, 0.025], [0.0, 0.0, 1e-3]),  # po vynechání nul jen 1 bod
        ([0.1, 0.1], [1e-2, 1e-3]),  # stejné kroky
        ([[0.1, 0.05]], [[1e-2, 1e-3]]),  # 2D vstup
    ],
)
def test_observed_order_rejects_bad_input(h, err):
    with pytest.raises(ValueError):
        observed_order(h, err)


def test_observed_order_rejects_non_numeric():
    with pytest.raises(TypeError):
        observed_order(["a", "b"], [1.0, 2.0])


def test_convergence_table_content():
    table = convergence_table([0.1, 0.05, 0.025], [1e-2, 2.5e-3, 6.25e-4])
    lines = table.splitlines()
    assert len(lines) == 4
    assert lines[0].split() == ["h", "chyba", "poměr", "řád"]
    assert lines[1].split()[2:] == ["—", "—"]
    assert lines[2].split()[2:] == ["4.00", "2.00"]
    assert lines[3].split()[2:] == ["4.00", "2.00"]


def test_convergence_table_custom_labels_and_zero_error():
    table = convergence_table([1.0, 0.5], [1e-3, 0.0], label_h="N", label_err="|e|")
    header, first, second = table.splitlines()
    assert header.split() == ["N", "|e|", "poměr", "řád"]
    assert second.split()[2:] == ["—", "—"]


def test_assert_order_passes_and_fails():
    err = 5.0 * H**2
    assert_order(H, err, expected=2)
    assert_order(H, err, expected=2.2, tol=0.25)
    with pytest.raises(AssertionError, match="řád konvergence"):
        assert_order(H, err, expected=1)
    with pytest.raises(AssertionError, match="očekávaného 4"):
        assert_order(H, err, expected=4, tol=0.1)


def test_assert_order_rejects_bad_tolerance():
    with pytest.raises(ValueError):
        assert_order(H, H, expected=1, tol=-0.1)


def test_assert_close():
    assert_close(0.1 + 0.2, 0.3)
    assert_close(np.array([1.0, np.nan]), np.array([1.0 + 1e-9, np.nan]), rtol=1e-8)
    assert_close(1e-20, 0.0, atol=1e-15)
    with pytest.raises(AssertionError, match="neshodují") as excinfo:
        assert_close([1.0, 2.0], [1.0, 2.1], rtol=1e-3, msg="Zkontroluj vzorec.")
    assert "Zkontroluj vzorec." in str(excinfo.value)
    with pytest.raises(AssertionError):
        assert_close([1.0, 2.0], [1.0, 2.0, 3.0])
    with pytest.raises(ValueError):
        assert_close(1.0, 1.0, rtol=-1.0)


# ---------------------------------------------------------------- bench


def test_bench_returns_positive_float():
    t = bench(sum, range(100), repeat=3)
    assert isinstance(t, float)
    assert 0 < t < 0.01


def test_bench_passes_args_and_kwargs_and_warms_up():
    calls = []

    def f(a, *, b):
        calls.append((a, b))

    bench(f, 1, b=2, repeat=2, number=3, warmup=4)
    assert calls == [(1, 2)] * (4 + 2 * 3)


def test_bench_auto_number_reaches_minimum_measurement_time():
    calls = 0

    def f():
        nonlocal calls
        calls += 1
        time.sleep(0.003)

    t = bench(f, repeat=2, warmup=0)
    assert t == pytest.approx(0.003, rel=0.5, abs=0.002)
    # alespoň 20 ms na měření => alespoň 5 volání po ~3 ms v každém měření
    assert calls >= 2 * 5


def test_bench_slow_function_uses_single_call():
    calls = 0

    def f():
        nonlocal calls
        calls += 1
        time.sleep(0.025)

    t = bench(f, repeat=2, warmup=1)
    assert t >= 0.02
    assert calls == 1 + 2


@pytest.mark.parametrize(
    ("kwargs", "exc"),
    [
        ({"repeat": 0}, ValueError),
        ({"number": 0}, ValueError),
        ({"warmup": -1}, ValueError),
        ({"repeat": 2.5}, TypeError),
        ({"number": True}, TypeError),
    ],
)
def test_bench_validates_parameters(kwargs, exc):
    with pytest.raises(exc):
        bench(sum, [1, 2], **kwargs)


def test_bench_rejects_non_callable():
    with pytest.raises(TypeError):
        bench(42)


def test_fit_exponent_synthetic():
    n = np.array([100, 200, 400, 800])
    assert fit_exponent(n, 1e-9 * n**2) == pytest.approx(2.0, abs=1e-12)
    assert fit_exponent(n, 3e-7 * n * np.log(n)) == pytest.approx(1.1, abs=0.1)
    with pytest.raises(ValueError):
        fit_exponent([1, 2], [1.0, 0.0])
    with pytest.raises(ValueError):
        fit_exponent([1, 2, 3], [1.0, 2.0])


def test_scaling_returns_arrays_and_calls_make_args():
    seen = []

    def make_args(n):
        seen.append(n)
        return (np.ones(n),)

    sizes, times = scaling(make_args, np.sum, [1000, 2000, 4000], repeat=2)
    assert seen == [1000, 2000, 4000]
    np.testing.assert_array_equal(sizes, [1000, 2000, 4000])
    assert times.shape == (3,) and np.all(times > 0)


def test_scaling_non_tuple_args_and_exponent_of_sleep():
    sizes, times = scaling(lambda n: n, lambda n: time.sleep(n * 1e-3), [5, 10, 20], repeat=1)
    assert fit_exponent(sizes, times) == pytest.approx(1.0, abs=0.25)


def test_scaling_validates_input():
    with pytest.raises(ValueError):
        scaling(lambda n: (n,), abs, [])
    with pytest.raises(ValueError):
        scaling(lambda n: (n,), abs, [0, 10])
    with pytest.raises(TypeError):
        scaling(lambda n: (n,), abs, [10], repeats=3)


# ---------------------------------------------------------------- figcheck


@pytest.fixture
def good_fig():
    x = np.linspace(0.0, 1.0, 11)
    fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
    ax.plot(x, x**2, label="$x^2$")
    ax.plot(x, x**3, label="$x^3$")
    ax.set(xlabel="čas t [s]", ylabel="poloha x [m]", title="Mocniny")
    ax.legend()
    yield fig
    plt.close(fig)


def test_check_figure_passes(good_fig, capsys):
    check_figure(
        good_fig,
        n_axes=1,
        title=True,
        n_lines=2,
        legend=True,
        xscale="linear",
        yscale="linear",
    )
    assert "OK – graf splňuje kontrolu" in capsys.readouterr().out


def test_check_figure_label_substrings(good_fig):
    check_figure(good_fig, xlabel="[s]", ylabel="[m]", title="Mocn")
    with pytest.raises(AssertionError, match=r"popisek osy x .*'\[ms\]'"):
        check_figure(good_fig, xlabel="[ms]")
    with pytest.raises(AssertionError, match="titulek"):
        check_figure(good_fig, title="Exponenciála")


@pytest.mark.parametrize(
    ("kwargs", "pattern"),
    [
        ({"n_axes": 2}, "podgrafů"),
        ({"n_lines": 3}, "čar"),
        ({"xscale": "log"}, "měřítko"),
        ({"yscale": "log"}, "na ose y"),
        ({"aspect_equal": True}, "stejné měřítko"),
    ],
)
def test_check_figure_fails_on_mismatch(good_fig, kwargs, pattern):
    with pytest.raises(AssertionError, match=pattern):
        check_figure(good_fig, **kwargs)


def test_check_figure_missing_labels_title_legend():
    fig, ax = plt.subplots()
    ax.plot([1, 2], [3, 4])
    with pytest.raises(AssertionError, match="popisek osy x"):
        check_figure(fig)
    ax.set_xlabel("x [m]")
    with pytest.raises(AssertionError, match="popisek osy y"):
        check_figure(fig)
    ax.set_ylabel("y [m]")
    check_figure(fig)
    with pytest.raises(AssertionError, match="titulek"):
        check_figure(fig, title=True)
    with pytest.raises(AssertionError, match="legendu"):
        check_figure(fig, legend=True)
    plt.close(fig)


def test_check_figure_reports_first_failing_property():
    fig, ax = plt.subplots()
    ax.plot([1, 2], [3, 4])
    # chybí popisky i legenda i log měřítko -> hlásí se první v pořadí (počet os)
    with pytest.raises(AssertionError, match="podgrafů"):
        check_figure(fig, n_axes=2, legend=True, xscale="log")
    with pytest.raises(AssertionError, match="popisek osy x"):
        check_figure(fig, legend=True, xscale="log")
    plt.close(fig)


def test_check_figure_shared_axes_supxlabel_and_colorbar():
    fig, axs = plt.subplots(2, 2, sharex=True, sharey=True, layout="constrained")
    for ax in axs.flat:
        ax.loglog([1, 10], [1, 100])
    axs[1, 0].set_xlabel("h")
    axs[1, 1].set_xlabel("h")
    fig.supylabel("chyba")
    check_figure(fig, n_axes=4, n_lines=4, xscale="log", yscale="log")
    check_figure(fig, n_lines=[1, 1, 1, 1])
    with pytest.raises(AssertionError, match=r"Podgraf č\. 2 .*0 čar"):
        axs[0, 1].lines[0].remove()
        check_figure(fig, n_lines=[1, 1, 1, 1])
    with pytest.raises(AssertionError, match="titulek"):
        check_figure(fig, title=True)
    fig.suptitle("Konvergence")
    check_figure(fig, title=True)
    plt.close(fig)

    fig, ax = plt.subplots()
    im = ax.imshow(np.arange(4.0).reshape(2, 2))
    fig.colorbar(im, ax=ax)
    ax.set(xlabel="x", ylabel="y", aspect="equal")
    check_figure(fig, n_axes=1, aspect_equal=True)
    plt.close(fig)


def test_check_figure_figure_legend_and_hidden_axes():
    fig, axs = plt.subplots(1, 2)
    axs[0].plot([0, 1], label="a")
    axs[0].set(xlabel="x", ylabel="y")
    axs[1].set_visible(False)
    fig.legend()
    check_figure(fig, n_axes=1, legend=True, n_lines=1)
    plt.close(fig)


def test_check_figure_rejects_bad_arguments():
    fig, ax = plt.subplots()
    with pytest.raises(TypeError, match="Axes"):
        check_figure(ax)
    with pytest.raises(TypeError):
        check_figure("graf")
    with pytest.raises(ValueError):
        check_figure(fig, xscale="logaritmicke")
    with pytest.raises(ValueError):
        check_figure(fig, n_axes=0)
    with pytest.raises(TypeError):
        check_figure(fig, n_lines=1.5)
    with pytest.raises(TypeError):
        check_figure(fig, xlabel=None)
    plt.close(fig)


def test_check_figure_empty_figure():
    fig = plt.figure()
    with pytest.raises(AssertionError, match="žádný graf"):
        check_figure(fig)
    plt.close(fig)
