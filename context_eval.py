"""Export blind prompts and score one paired trial. No network calls."""
import argparse
import hashlib
import json
from pathlib import Path

from bracketology import by_net, load_profiles, read_csv, score, validate

NET = ("net",)
QUADS = ("q1", "q2", "q3", "q4")
VIEWS = {"net": NET, "quadrants": QUADS, "combined": NET + QUADS}


def prompts(profiles: dict) -> dict[str, str]:
    result = {}
    for name, columns in VIEWS.items():
        lines = ["Choose four teams for four NCAA at-large bids using only the table.",
                 "Return four distinct IDs separated by spaces on line one.",
                 "On subsequent lines explain the closest call using the supplied evidence."]
        if "net" in columns:
            lines.append("NET is a rank. Lower is better.")
        if "q1" in columns:
            lines.append("Q1 through Q4 are win-loss records from strongest to weakest opponent/location groups.")
        lines.append("ID " + " ".join(columns).upper())
        for key, row in profiles.items():
            lines.append(" ".join([key] + [row[c] for c in columns]))
        result[name] = "\n".join(lines)
    return result


def template(profiles: dict) -> dict:
    return {"model": "", "trial": "", "responses": {
        name: {"prompt": text, "answer": ""} for name, text in prompts(profiles).items()
    }}


def required(obj: dict, field: str) -> str:
    value = obj.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing text for {field}")
    return value.strip()


def evaluate(data: dict, profiles: dict) -> dict:
    if not isinstance(data, dict):
        raise ValueError("Expected a trial object")
    result = {key: required(data, key) for key in ("model", "trial")}
    entries = data.get("responses")
    if not isinstance(entries, dict) or set(entries) != set(VIEWS):
        raise ValueError("Expected exactly net, quadrants and combined")
    runs = {}
    for name, text in prompts(profiles).items():
        entry = entries[name]
        if not isinstance(entry, dict) or entry.get("prompt") != text:
            raise ValueError(f"{name}: prompt differs from the current export")
        answer = required(entry, "answer")
        first, _, reason = answer.partition("\n")
        picks = first.upper().split()
        validate(picks, profiles)
        if not reason.strip():
            raise ValueError(f"{name}: missing closest-call explanation")
        runs[name] = {"picks": picks, "explanation": reason.strip(),
                      "prompt_sha256": hashlib.sha256(text.encode()).hexdigest()}

    selected = {r["id"] for r in read_csv("outcomes.csv") if r["bid"] == "in"}
    if len(selected) != 4 or not selected <= profiles.keys():
        raise ValueError("Invalid reference bids")
    baseline = by_net(profiles)
    result["net_sort"] = {"picks": baseline, "matches": score(baseline, selected)}
    reference = set(runs["net"]["picks"])
    for row in runs.values():
        ids = row["picks"]
        row.update(matches=score(ids, selected), added=sorted(set(ids) - reference),
                   dropped=sorted(reference - set(ids)))
    result["responses"] = runs
    return result


def unique(pairs: list) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate key: {key}")
        result[key] = value
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--score", type=Path, help="Completed JSON trial")
    args = parser.parse_args()
    profiles = load_profiles()
    try:
        if args.score:
            data = json.loads(args.score.read_text(encoding="utf-8"), object_pairs_hook=unique)
            output = evaluate(data, profiles)
        else:
            output = template(profiles)
        print(json.dumps(output, indent=2))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
