import hashlib
import time

import bcrypt


def md5_hash(pw):
    return hashlib.md5(pw.encode()).hexdigest()


def sha256_hash(pw):
    return hashlib.sha256(pw.encode()).hexdigest()


def bcrypt_hash(pw, rounds=12):
    return bcrypt.hashpw(pw.encode(), bcrypt.gensalt(rounds))


def bcrypt_verify(pw, hashed):
    return bcrypt.checkpw(pw.encode(), hashed)


if __name__ == "__main__":
    pw = "password"
    print("md5:   ", md5_hash(pw))
    print("sha256:", sha256_hash(pw))

    start = time.perf_counter()
    h = bcrypt_hash(pw)
    print("bcrypt:", h.decode(), f"({(time.perf_counter() - start) * 1000:.0f} ms)")

    print("right password:", bcrypt_verify(pw, h))
    print("wrong password:", bcrypt_verify("hunter2", h))
