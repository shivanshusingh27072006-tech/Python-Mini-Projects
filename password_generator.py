import secrets
import string
def generate(length=16):
    if length < 8: raise ValueError("Use at least 8 characters")
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    return "".join(secrets.choice(alphabet) for _ in range(length))
if __name__ == "__main__":
    try:
        length = int(input("Password length (minimum 8): "))
        print("Generated password:", generate(length))
        print("Store it in a password manager; do not reuse passwords.")
    except ValueError as exc: print("Error:", exc)
