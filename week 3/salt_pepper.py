import hashlib
import hmac
import os

PEPPER = os.environ.get("PEPPER", "dev-pepper-change-me").encode()


def plain(pw):
    return hashlib.sha256(pw.encode()).hexdigest()


def salted(pw, salt):
    return hashlib.sha256(salt + pw.encode()).hexdigest()


def peppered(pw, salt):
    return hmac.new(PEPPER, salt + pw.encode(), hashlib.sha256).hexdigest()


if __name__ == "__main__":
    pw = "user123password"

    print("no salt")
    print(" ", plain(pw))
    print(" ", plain(pw))

    print("with salt")
    s1, s2 = os.urandom(16), os.urandom(16)
    print(" ", salted(pw, s1))
    print(" ", salted(pw, s2))

    print("with salt + pepper")
    print(" ", peppered(pw, s1))
    print(" ", peppered(pw, s2))
