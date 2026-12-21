import csv
import hashlib
import os
from datetime import datetime

FOLDER = "test_files"
BASELINE = "baseline.csv"


def hash_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def build_baseline(folder=FOLDER, out=BASELINE):
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["filename", "sha256", "timestamp"])
        for name in sorted(os.listdir(folder)):
            path = os.path.join(folder, name)
            if os.path.isfile(path):
                w.writerow([name, hash_file(path), datetime.now().isoformat(timespec="seconds")])


def make_samples(folder=FOLDER):
    os.makedirs(folder, exist_ok=True)
    for i in range(1, 4):
        with open(os.path.join(folder, f"file{i}.txt"), "w") as f:
            f.write(f"sample file {i}\n")


if __name__ == "__main__":
    make_samples()
    build_baseline()
    print(open(BASELINE).read())
