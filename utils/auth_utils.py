import bcrypt


def hash_password(password):

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    return hashed


def verify_password(password, hashed):

    return bcrypt.checkpw(password.encode(), hashed)