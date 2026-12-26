"""4. 🤖 Dílna · Převzal/a bys tento výpočet?"""

import argparse


def distance_m(speed_kmh, seconds):
    """Dráha v metrech při konstantní rychlosti."""
    raise NotImplementedError("TODO")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Dráha při konstantní rychlosti.")
    parser.add_argument("speed_kmh", type=float, help="rychlost v km/h")
    parser.add_argument("seconds", type=float, help="čas v sekundách")
    args = parser.parse_args()
    print(distance_m(args.speed_kmh, args.seconds), "m")
