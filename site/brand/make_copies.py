"""Write the black and white copies of the master SVGs: python site/brand/make_copies.py

A copy is its master with `currentColor` replaced, nothing else. Never edit a copy by hand.
"""
from pathlib import Path

HERE = Path(__file__).parent
MASTERS = ("strudel-pack-logo", "strudel-pack-favicon")
COLORS = {"black": b"#000000", "white": b"#FFFFFF"}


def copies() -> dict[str, bytes]:
    return {
        f"{master}-{name}.svg": (HERE / f"{master}.svg").read_bytes().replace(b"currentColor", color)
        for master in MASTERS
        for name, color in COLORS.items()
    }


if __name__ == "__main__":
    for filename, data in copies().items():
        (HERE / filename).write_bytes(data)
        print(filename)
