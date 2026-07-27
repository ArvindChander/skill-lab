import argparse
import csv
import json
from pathlib import Path

from queue_lens.classifier import rank_ticket


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, default=Path("prioritized.csv"))
    args = parser.parse_args()

    ranked = []
    for line in args.input.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        ranked.append(rank_ticket(row["id"], row["text"], row.get("vip", False)))

    ranked.sort(key=lambda item: item.priority, reverse=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["ticket_id", "priority", "reason"])
        for item in ranked:
            writer.writerow([item.ticket_id, item.priority, item.reason])


if __name__ == "__main__":
    main()
