"""Read-only comparison against public upstream default branch heads."""
import argparse
import json
from urllib.request import urlopen
from toolkit import LOCK, inventory, require
import re


def check():
    inventory()
    heads = {}
    for key, source in LOCK["sources"].items():
        repo = source["repository"].removeprefix("https://github.com/")
        require(re.fullmatch(r"[\w.-]+/[\w.-]+", repo), "Invalid repository")
        if repo not in heads:
            with urlopen(f"https://api.github.com/repos/{repo}/commits/HEAD", timeout=20) as res:
                heads[repo] = json.load(res)["sha"]
        status = "same head" if heads[repo] == source["commit"] else "different head, review required"
        print(key, source["commit"], heads[repo], status)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", required=True)
    parser.parse_args()
    try:
        check()
    except (ValueError, OSError, KeyError) as exc:
        parser.error(str(exc))
