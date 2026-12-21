import os
import re

SIGNATURES = [r"eval\(", r"base64\.b64decode", r"socket\.connect", r"exec\(", r"import os"]


def scan_file(path):
    try:
        with open(path, "r", errors="ignore") as f:
            text = f.read()
    except OSError:
        return []
    return [s for s in SIGNATURES if re.search(s, text)]


def scan_folder(folder):
    hits = {}
    for root, _, files in os.walk(folder):
        for name in files:
            path = os.path.join(root, name)
            found = scan_file(path)
            if found:
                hits[path] = found
    return hits


if __name__ == "__main__":
    os.makedirs("scan_demo", exist_ok=True)
    with open("scan_demo/clean.py", "w") as f:
        f.write("print('hello')\n")
    with open("scan_demo/sus.py", "w") as f:
        f.write("import os, base64\nexec(base64.b64decode(data))\n")

    for path, found in scan_folder("scan_demo").items():
        print(path, "->", found)
