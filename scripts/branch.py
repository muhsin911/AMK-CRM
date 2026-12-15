"""List the planned branches, or start one from an up-to-date main.

uv run scripts/branch.py        list every branch
uv run scripts/branch.py 29     start branch number 29
"""

import subprocess
import sys
from pathlib import Path

BRANCH_FILE = Path(__file__).with_name("branches.txt")


def load_branches() -> dict[int, str]:
    branches: dict[int, str] = {}
    for line in BRANCH_FILE.read_text(encoding="utf-8").splitlines():
        number, name = line.split("|", 1)
        branches[int(number)] = name
    return branches


def git(*args: str) -> str:
    result = subprocess.run(["git", *args], capture_output=True, text=True, check=True)
    return result.stdout.strip()


def main() -> int:
    branches = load_branches()
    if len(sys.argv) == 1:
        for number, name in branches.items():
            print(f"{number:02d}  {name}")
        return 0

    name = branches.get(int(sys.argv[1]))
    if name is None:
        print(f"No branch number {sys.argv[1]} in {BRANCH_FILE.name}", file=sys.stderr)
        return 1

    git("switch", "main")
    if git("remote"):
        git("pull", "--ff-only")
    git("switch", "-c", name)
    print(f"On {name}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())