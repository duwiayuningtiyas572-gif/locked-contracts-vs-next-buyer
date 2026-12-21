"""Locked Contracts vs Next Buyer.

One line calling AI stocks over Bitcoin for the next 12 months:
the hyperscalers' spending is already locked into multi-year GPU
and power contracts, while Bitcoin's only contract is the next buyer.
"""

import os

ENTRY = (
    "AI stocks will beat Bitcoin over the next 12 months: Microsoft, "
    "Amazon and Google are locked into multi-year GPU and power "
    "contracts; Bitcoin's only contract is the next buyer."
)


def check_entry() -> None:
    # Competition gate: 1-180 characters, naming AI stocks and Bitcoin,
    # with an unhedged call for the next 12 months.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert "AI stocks" in ENTRY and "Bitcoin" in ENTRY
    assert "next 12 months" in ENTRY


def main() -> None:
    check_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Write the line exactly as judged: no trailing newline, so the
    # file holds precisely the 176 characters of the call.
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
