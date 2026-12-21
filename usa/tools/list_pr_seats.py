#!/usr/bin/env python3
"""Seats per state under the open-list PR proposal, and a tile map of them.

The proposal (docs/list-pr-in-the-usa.md) sizes the House by the Wyoming rule,
apportions it by Huntington-Hill, with at least one seat each, to get each
state's "base number", and then doubles every base number: half the seats are won in multi-member districts
inside each state, half are added in a nationwide top-up. DC and Puerto Rico
are apportioned like states.

    python3 usa/tools/list_pr_seats.py [--year 2020]

Prints the table and writes the tile map, docs/img/list-pr-seats-<year>.svg,
and the same numbers as an HTML table, docs/_includes/list-pr-seats-<year>.html,
which the seats page includes under the map.
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "usa" / "tools"))
sys.path.insert(0, str(ROOT / "shared" / "tools"))
from allocation import huntington_hill, smallest_unit_size  # noqa: E402
from apportion import build  # noqa: E402
from apportionment import NAMES  # noqa: E402

# Tile positions (column, row) on an 11 x 8 grid, roughly where each state is.
TILES = {
    "AK": (0, 0), "ME": (10, 0),
    "WI": (5, 1), "VT": (9, 1), "NH": (10, 1),
    "WA": (0, 2), "ID": (1, 2), "MT": (2, 2), "ND": (3, 2), "MN": (4, 2),
    "IL": (5, 2), "MI": (6, 2), "NY": (8, 2), "MA": (9, 2),
    "OR": (0, 3), "NV": (1, 3), "WY": (2, 3), "SD": (3, 3), "IA": (4, 3),
    "IN": (5, 3), "OH": (6, 3), "PA": (7, 3), "NJ": (8, 3), "CT": (9, 3),
    "RI": (10, 3),
    "CA": (0, 4), "UT": (1, 4), "CO": (2, 4), "NE": (3, 4), "MO": (4, 4),
    "KY": (5, 4), "WV": (6, 4), "VA": (7, 4), "MD": (8, 4), "DE": (9, 4),
    "AZ": (1, 5), "NM": (2, 5), "KS": (3, 5), "AR": (4, 5), "TN": (5, 5),
    "NC": (6, 5), "SC": (7, 5), "DC": (8, 5),
    "OK": (3, 6), "LA": (4, 6), "MS": (5, 6), "AL": (6, 6), "GA": (7, 6),
    "HI": (0, 7), "TX": (3, 7), "FL": (8, 7), "PR": (10, 7),
}

# Where the total goes: an empty stretch of the bottom row, two tiles wide.
TOTAL_TILE = (5, 7)

# Light-to-dark blues; a tile's shade is its rank among the distinct seat counts.
SHADES = ["#dbe9f6", "#bcd5ec", "#9cc1e1", "#7aaad4", "#5b93c6",
          "#3f7cb6", "#2c66a3", "#1f528d", "#163f73", "#0f2d57"]


def seats_per_state(year):
    """{unit: (population, base number, total seats)} for the 50 states, DC and PR."""
    populations = build(year, include_dc=True, include_pr=True)
    house = smallest_unit_size(populations)
    base = huntington_hill(populations, house)
    return {unit: (populations[unit], base[unit], 2 * base[unit]) for unit in populations}


def shade_for(seats, levels):
    """The shade for a seat count, spreading the distinct counts over the palette."""
    position = levels.index(seats) / max(1, len(levels) - 1)
    return SHADES[round(position * (len(SHADES) - 1))]


def tile_map_svg(table, year):
    tile, gap, margin = 64, 4, 8
    columns = max(column for column, _ in TILES.values()) + 1
    rows = max(row for _, row in TILES.values()) + 1
    width = margin * 2 + columns * tile + (columns - 1) * gap
    height = margin * 2 + rows * tile + (rows - 1) * gap
    levels = sorted({seats for _, _, seats in table.values()})
    total = sum(seats for _, _, seats in table.values())
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
             f'role="img" font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',Roboto,'
             f'Helvetica,Arial,sans-serif">',
             f'<title>Seats per state under open-list PR, {year} census: {total} in all</title>']
    for unit, (column, row) in TILES.items():
        _, _, seats = table[unit]
        x = margin + column * (tile + gap)
        y = margin + row * (tile + gap)
        fill = shade_for(seats, levels)
        ink = "#0d0f13" if SHADES.index(fill) < 5 else "#ffffff"
        parts.append(
            f'<g><title>{NAMES[unit]}: {seats} seats</title>'
            f'<rect x="{x}" y="{y}" width="{tile}" height="{tile}" rx="5" fill="{fill}"/>'
            f'<text x="{x + tile / 2}" y="{y + 22}" text-anchor="middle" font-size="13" '
            f'fill="{ink}" opacity=".8">{unit}</text>'
            f'<text x="{x + tile / 2}" y="{y + 50}" text-anchor="middle" font-size="22" '
            f'font-weight="600" fill="{ink}">{seats}</text></g>')
    x = margin + TOTAL_TILE[0] * (tile + gap)
    y = margin + TOTAL_TILE[1] * (tile + gap)
    parts.append(
        f'<g><rect x="{x}" y="{y}" width="{2 * tile + gap}" height="{tile}" rx="5" '
        f'fill="#2a2e36" stroke="#9a978f"/>'
        f'<text x="{x + tile + gap / 2}" y="{y + 22}" text-anchor="middle" font-size="13" '
        f'fill="#e8e6e1" opacity=".8">Total</text>'
        f'<text x="{x + tile + gap / 2}" y="{y + 50}" text-anchor="middle" font-size="22" '
        f'font-weight="600" fill="#e8e6e1">{total:,}</text></g>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def seat_table_html(table, year):
    """The map's numbers as a table, in alphabetical order, sortable by name and population."""
    rows = []
    for unit in sorted(table, key=lambda unit: NAMES[unit]):
        population, base, seats = table[unit]
        rows.append(f"<tr><td>{NAMES[unit]}</td><td data-value=\"{population}\">{population:,}</td>"
                    f"<td>{base}</td><td>{seats}</td></tr>")
    population_total = sum(population for population, _, _ in table.values())
    base_total = sum(base for _, base, _ in table.values())
    seat_total = sum(seats for _, _, seats in table.values())
    return (
        '<div class="scroll">\n<table class="sortable">\n'
        f'<caption>{year} census. Population is the apportionment population.</caption>\n'
        '<thead><tr>'
        '<th aria-sort="ascending"><button type="button" data-column="0">State</button></th>'
        '<th><button type="button" data-column="1" data-first="descending">Population</button></th>'
        '<th>Base number</th><th>Seats</th></tr></thead>\n'
        '<tbody>\n' + "\n".join(rows) + '\n</tbody>\n'
        f'<tfoot><tr><th>Total</th><th>{population_total:,}</th><th>{base_total}</th>'
        f'<th>{seat_total:,}</th></tr></tfoot>\n'
        '</table>\n</div>\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--year", type=int, default=2020, choices=(2000, 2010, 2020))
    arguments = parser.parse_args()

    if set(TILES) != set(NAMES):
        raise ValueError(f"tile grid and state list differ: {set(TILES) ^ set(NAMES)}")
    table = seats_per_state(arguments.year)
    for unit, (population, base, seats) in sorted(table.items(), key=lambda item: -item[1][2]):
        print(f"{unit}  {population:>11,}  base {base:>3}  seats {seats:>3}")
    print(f"total: base {sum(b for _, b, _ in table.values())}, "
          f"seats {sum(s for _, _, s in table.values())}")
    out = ROOT / "docs" / "img" / f"list-pr-seats-{arguments.year}.svg"
    out.write_text(tile_map_svg(table, arguments.year), encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)}")
    out = ROOT / "docs" / "_includes" / f"list-pr-seats-{arguments.year}.html"
    out.write_text(seat_table_html(table, arguments.year), encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
