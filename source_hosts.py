"""Count source URLs by hostname from a local text manifest."""
import argparse
from collections import Counter
import json
from pathlib import Path
from urllib.parse import urlsplit


def tally(lines):
    counts = Counter()
    for number, line in enumerate(lines, 1):
        url = line.strip()
        if not url:
            continue
        try:
            parts = urlsplit(url)
            host = parts.hostname
            if parts.scheme not in {"http", "https"} or not host or any(c.isspace() for c in host):
                raise ValueError
        except ValueError:
            raise ValueError(f"line {number}: expected an HTTP or HTTPS URL") from None
        counts[host.rstrip(".")] += 1
    return dict(sorted(counts.items()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        with args.manifest.open(encoding="utf-8-sig") as stream:
            print(json.dumps(tally(stream), indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
