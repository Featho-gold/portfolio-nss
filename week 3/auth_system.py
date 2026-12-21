import hashlib
import hmac
import os

import bcrypt

from s1_strength import check_strength
from s4_totp import TOTPAuthenticator

PEPPER = os.environ.get("PEPPER", "dev-pepper-change-me").encode()


def _prehash(pw):
    return hmac.new(PEPPER, pw.encode(), hashlib.sha256).digest()


class AuthSystem:
    def __init__(self):
        self.users = {}

    def register_user(self, username, password):
        if username in self.users:
            return False, "username taken"

        result = check_strength(password)
        if result["common"] or result["score"] < 5:
            return False, "weak password: " + ", ".join(result["tips"])

        hashed = bcrypt.hashpw(_prehash(password), bcrypt.gensalt(12))
        totp = TOTPAuthenticator()
        self.users[username] = {"hash": hashed, "secret": totp.secret}
        return True, totp.uri(username)

    def authenticate(self, username, password, code=None):
        user = self.users.get(username)
        if user is None:
            bcrypt.checkpw(b"x", bcrypt.hashpw(b"x", bcrypt.gensalt(12)))
            return False, "invalid credentials"

        if not bcrypt.checkpw(_prehash(password), user["hash"]):
            return False, "invalid credentials"
        if code is None:
            return False, "2fa code required"
        if not TOTPAuthenticator(user["secret"]).verify(code):
            return False, "invalid 2fa code"
        return True, "ok"


if __name__ == "__main__":
    system = AuthSystem()
    good = "Tr0ub4dor&3-Horse!"

    print(system.register_user("alice", "password"))
    print(system.register_user("alice", good))

    code = TOTPAuthenticator(system.users["alice"]["secret"]).now()
    print(system.authenticate("alice", "wrongpass", code))
    print(system.authenticate("alice", good))
    print(system.authenticate("alice", good, "000000"))
    print(system.authenticate("alice", good, code))
