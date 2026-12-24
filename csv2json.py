import csv
import json
import sys


def main(path: str) -> None:
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
