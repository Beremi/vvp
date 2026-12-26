"""6. 🧑‍🏫 Traceback a tutor"""


def parse_line(line):
    """Rozdělí řádek 'název;hodnota' na dvojici (název, hodnota)."""
    name, value = line.split(";")
    return name, value


def add_offset(value, offset):
    """Přičte ke změřené hodnotě kalibrační posun."""
    return value + offset


def calibrate(line, offset):
    """Načte řádek a přičte k hodnotě posun."""
    name, value = parse_line(line)
    return name, add_offset(value, offset)


calibrate("teplota;21.5", 4)
