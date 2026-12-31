# Source Host Tally

Check how many document sources come from each host before importing a crawl or retrieval dataset. The command reads a UTF-8 text file with one HTTP or HTTPS URL per line and prints a JSON count by hostname. It never requests the URLs or prints their paths and query strings. Blank lines are skipped.

Clone this repository and run with Python 3.10 or later. No dependencies are required.

    python -B source_hosts.py sample.txt

The example reports two URLs from example.com and one from example.org. Each input line counts once, including duplicates. Invalid input exits with status 2.

Run tests with python -B -m unittest -v.
