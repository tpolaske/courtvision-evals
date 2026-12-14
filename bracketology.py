"""Replay the 2025 men's tournament bubble. Python 3.10+, standard library only."""
import argparse
import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
BIDS = 4


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def load_profiles() -> dict[str, dict[str, str]]:
    rows = read_csv("profiles.csv")
    profiles = {row["id"]: row for row in rows}
    if len(rows) != 8 or len(profiles) != len(rows):
        raise ValueError("Expected eight distinct profiles")
    return profiles


def by_net(profiles: dict[str, dict[str, str]]) -> list[str]:
    return sorted(profiles, key=lambda key: int(profiles[key]["net"]))[:BIDS]


def validate(picks: list[str], profiles: dict) -> None:
    if len(picks) != BIDS or len(set(picks)) != BIDS or set(picks) - profiles.keys():
        raise ValueError("Choose four different IDs from A through H.")


def prompt(profiles: dict[str, dict[str, str]]) -> str:
    lines = [
        "Choose four teams for four NCAA at-large bids. Use only these records.",
        "NET is a rank (lower is better). Q1 through Q4 are wins-losses",
        "against the strongest through weakest opponent/location groups.",
        "Return four space-separated IDs first, then explain the closest call.",
        "ID  NET    Q1     Q2     Q3     Q4",
    ]
    for key, row in profiles.items():
        records = "  ".join(f"{row[q]:>5}" for q in ("q1", "q2", "q3", "q4"))
        lines.append(f"{key}   {row['net']:>3}  {records}")
    return "\n".join(lines)


def score(picks: list[str], selected: set[str]) -> int:
    return len(set(picks) & selected)


def reveal(profiles: dict, picks: list[str] | None) -> str:
    outcomes = read_csv("outcomes.csv")
    names = {r["id"]: r["team"] for r in outcomes}
    selected = {r["id"] for r in outcomes if r["bid"] == "in"}
    if names.keys() != profiles.keys() or len(outcomes) != 8 or len(selected) != BIDS:
        raise ValueError("Outcome file does not match the challenge")
    lines = ["2025 bubble replay | committee agreement"]
    entries = [("NET", by_net(profiles))]
    if picks is not None:
        validate(picks, profiles)
        entries.append(("Submitted", picks))
    for label, ids in entries:
        lines.append(f"\n{label}: {score(ids, selected)}/{BIDS} bids matched")
        lines.append("Picked: " + ", ".join(names[i] for i in ids))
        for title, group in [("Extra", set(ids) - selected), ("Missed", selected - set(ids))]:
            lines.append(title + ": " + (", ".join(names[i] for i in sorted(group)) or "none"))
    lines.append("\nID  Team              NET     Q1     Q2     Q3     Q4   Bid")
    for key, row in profiles.items():
        records = "  ".join(f"{row[q]:>5}" for q in ("q1", "q2", "q3", "q4"))
        bid = "IN" if key in selected else "OUT"
        lines.append(f"{key}   {names[key]:17} {row['net']:>3}  {records}   {bid}")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prompt", action="store_true", help="Print anonymous model input")
    mode.add_argument("--play", action="store_true", help="Pick four before the reveal")
    mode.add_argument("--picks", nargs=4, help="Score four IDs from a person or model")
    args = parser.parse_args()
    profiles = load_profiles()
    if args.prompt or args.play:
        print(prompt(profiles))
    if args.prompt:
        return
    picks = input("\nYour four IDs: ").split() if args.play else args.picks
    try:
        print(reveal(profiles, [p.upper() for p in picks] if picks is not None else None))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
