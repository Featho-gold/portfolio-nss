import time

from s2_hashing import md5_hash, sha256_hash, bcrypt_hash, bcrypt_verify

WORDLIST = ["123456", "admin", "letmein", "qwerty", "welcome",
            "monkey", "dragon", "password"]

HASHERS = {"md5": md5_hash, "sha256": sha256_hash}


def dictionary_attack(target_hash, hash_type):
    hasher = HASHERS[hash_type]
    start = time.perf_counter()
    for tries, guess in enumerate(WORDLIST, 1):
        if hasher(guess) == target_hash:
            ms = (time.perf_counter() - start) * 1000
            print(f"{hash_type}: cracked '{guess}' in {tries} guesses ({ms:.3f} ms)")
            return guess
    print(f"{hash_type}: no match")
    return None


if __name__ == "__main__":
    for name, fn in HASHERS.items():
        dictionary_attack(fn("password"), name)

    h = bcrypt_hash("password")
    start = time.perf_counter()
    bcrypt_verify("guess", h)
    per_guess = time.perf_counter() - start
    print(f"bcrypt: {per_guess * 1000:.0f} ms per guess, "
          f"10M guesses would take about {per_guess * 1e7 / 86400:.1f} days")
