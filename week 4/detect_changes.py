import csv
import os

from integrity import hash_file, FOLDER, BASELINE


def load_baseline(path=BASELINE):
    with open(path, newline="") as f:
        return {row["filename"]: row["sha256"] for row in csv.DictReader(f)}


def compare(folder=FOLDER, baseline_path=BASELINE):
    base = load_baseline(baseline_path)
    now = {n: hash_file(os.path.join(folder, n))
           for n in os.listdir(folder) if os.path.isfile(os.path.join(folder, n))}

    modified = [n for n in base if n in now and base[n] != now[n]]
    deleted = [n for n in base if n not in now]
    new = [n for n in now if n not in base]
    return modified, deleted, new


if __name__ == "__main__":
    modified, deleted, new = compare()
    print("modified:", modified or "none")
    print("deleted: ", deleted or "none")
    print("new:     ", new or "none")
