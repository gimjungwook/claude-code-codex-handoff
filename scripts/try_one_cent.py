"""Check a fictional order handoff. Run with no arguments for a worked example."""
import argparse
import json
from pathlib import Path
import sys

TOTALS = (4999, 5000, 5001, 5100)
PHASES = ("proposed", "approved")


def price(cents):
    return f"{cents // 100}.{cents % 100:02}"


def key(phase):
    if phase not in PHASES:
        raise ValueError("Choose proposed or approved.")
    return {
        price(n): ["online", "B3"] if phase == "approved" and n > 5000 else ["pickup", "B1"]
        for n in TOTALS
    }


def unique(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise ValueError("Use each amount only once.")
        result[name] = value
    return result


def grade(phase, answers):
    expected = key(phase)
    if not isinstance(answers, dict) or set(answers) != set(expected):
        raise ValueError("Use exactly 49.99, 50.00, 50.01 and 51.00 as the four keys.")
    rows = []
    for amount, (method, source) in expected.items():
        pair = answers[amount]
        if not (isinstance(pair, list) and len(pair) == 2
                and pair[0] in ("pickup", "online", "unknown")
                and pair[1] in ("B1", "B2", "B3", "unknown")):
            raise ValueError(f"{amount} needs a method and a note ID. See the prompt.")
        rows.append((amount, pair[0] == method, pair[1] == source))
    return rows


def report(rows):
    for amount, action, source in rows:
        missed = [label for label, ok in (("action", action), ("source", source)) if not ok]
        print(f"${amount}  {'check ' + ' and '.join(missed) if missed else 'ok'}")
    total = sum(action and source for _, action, source in rows)
    print(f"{total}/{len(rows)} orders with the right action and source")
    return total == len(rows)


def demo():
    print("One-cent test | Synthetic orders after approval")
    print("                 $49.99  $50.00  $50.01  $51.00")
    for title, applies in [
        ("Old rule", lambda n: False),
        ("New rule on all", lambda n: True),
        ("$50 or more", lambda n: n >= 5000),
        ("Over $50", lambda n: n > 5000),
    ]:
        sample = {price(n): ["online", "B3"] if applies(n) else ["pickup", "B1"]
                  for n in TOTALS}
        rows = grade("approved", sample)
        marks = "".join(f"{'pass' if a and s else 'miss':>8}" for _, a, s in rows)
        print(f"{title:<15}{marks}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", nargs="?", choices=PHASES)
    parser.add_argument("answers", nargs="?", type=Path, help="JSON answer file")
    args = parser.parse_args()
    if args.phase is None:
        demo()
        return 0
    if args.answers is None:
        parser.error("Give a JSON file after the phase.")
    try:
        with args.answers.open("rb") as file:
            data = file.read(8193)
        if len(data) > 8192:
            raise ValueError("Use a JSON answer of at most 8 KiB.")
        answers = json.loads(data.decode("utf-8-sig"), object_pairs_hook=unique)
        return 0 if report(grade(args.phase, answers)) else 1
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    sys.exit(main())
