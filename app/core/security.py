from sqlalchemy.orm import has_inherited_table
import bcrypt


def hash_password(password: str) -> str:
    salt = bcrypt.gensalt()
    hased = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hased.decode("utf-8")
