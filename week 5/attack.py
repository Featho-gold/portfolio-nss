import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

targets = {
    "gruyere": "https://google-gruyere.appspot.com/395276411553556759049058387665397034987/",
    "testphp": "http://testphp.vulnweb.com/",
    "testasp": "http://testasp.vulnweb.com/",
    "testhtml5": "http://testhtml5.vulnweb.com/",
    "testfire": "http://demo.testfire.net/",
}

failed = []

for name, url in targets.items():
    print(f"scanning {name}: {url}")
    result = subprocess.run(
        [
            "wapiti",
            "-u", url,
            "-f", "html",
            "-o", f"{name}_wapiti_report.html",
            "--max-scan-time", "600",
            "--store-session", str(BASE_DIR / ".wapiti" / "scans"),
            "--store-config", str(BASE_DIR / ".wapiti" / "config"),
            "--flush-session",
        ],
        cwd=BASE_DIR,
    )
    if result.returncode != 0:
        failed.append(name)

print("done, failed:", failed or "none")
