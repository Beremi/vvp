"""3. 🤖 Událost v čase"""

from scipy import integrate


def solve_decay():
    """Vrať sol_half, half_time."""

    raise NotImplementedError("TODO")


if __name__ == "__main__":
    solution, event_time = solve_decay()
    print("Čas události:", event_time)
    print("Poslední hodnota:", solution.y[0, -1])
