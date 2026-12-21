import pyotp
import qrcode


class TOTPAuthenticator:
    def __init__(self, secret=None, issuer="NSSec Seminar"):
        self.secret = secret or pyotp.random_base32()
        self.issuer = issuer
        self.totp = pyotp.TOTP(self.secret)

    def uri(self, user):
        return self.totp.provisioning_uri(name=user, issuer_name=self.issuer)

    def save_qr(self, user, path="totp_qr.png"):
        qrcode.make(self.uri(user)).save(path)
        return path

    def now(self):
        return self.totp.now()

    def verify(self, code):
        return self.totp.verify(code, valid_window=1)


if __name__ == "__main__":
    auth = TOTPAuthenticator()
    print("secret:", auth.secret)
    print("uri:", auth.uri("alice@example.com"))
    print("saved", auth.save_qr("alice@example.com"))

    code = auth.now()
    print("code:", code)
    print("valid:", auth.verify(code))
    print("000000 valid:", auth.verify("000000"))
