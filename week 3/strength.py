import math
import string

COMMON = {"password", "123456", "12345678", "qwerty", "letmein", "admin",
          "welcome", "iloveyou", "abc123", "password1", "pass123"}


def check_strength(pw):
    score = 0
    tips = []

    if len(pw) >= 8:
        score += 1
    else:
        tips.append("use at least 8 characters")
    if len(pw) >= 12:
        score += 1
    else:
        tips.append("12+ characters is better")

    pool = 0
    checks = [
        (any(c.islower() for c in pw), 26, "add lowercase"),
        (any(c.isupper() for c in pw), 26, "add uppercase"),
        (any(c.isdigit() for c in pw), 10, "add numbers"),
        (any(c in string.punctuation for c in pw), len(string.punctuation), "add symbols"),
    ]
    for present, size, tip in checks:
        if present:
            score += 1
            pool += size
        else:
            tips.append(tip)

    common = pw.lower() in COMMON
    if common:
        score = 0
        tips.append("this is a very common password")

    entropy = len(pw) * math.log2(pool) if pool else 0
    label = "weak" if score <= 2 else "medium" if score <= 4 else "strong"
    return {"score": score, "label": label, "entropy": round(entropy, 1),
            "common": common, "tips": tips}


if __name__ == "__main__":
    tests = ["Pass123", "MyP@ssw0rd", "password", "CorrectHorseBatteryStaple",
             "asdfghjkl", "x7$Lq!92mZp#Vw4t"]
    for pw in tests:
        r = check_strength(pw)
        print(f"{pw:27} {r['label']:7} {r['score']}/6  {r['entropy']} bits  {r['tips']}")
