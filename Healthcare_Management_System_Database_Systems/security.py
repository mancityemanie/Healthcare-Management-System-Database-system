import hashlib,hmac,os
def hash_password(password):
    if len(password)<12: raise ValueError("Use a password of at least 12 characters.")
    salt=os.urandom(16); rounds=310000
    digest=hashlib.pbkdf2_hmac("sha256",password.encode(),salt,rounds)
    return f"pbkdf2_sha256${rounds}${salt.hex()}${digest.hex()}"
def verify_password(password,stored):
    try:
        alg,rounds,salt,digest=stored.split("$")
        check=hashlib.pbkdf2_hmac("sha256",password.encode(),bytes.fromhex(salt),int(rounds)).hex()
        return alg=="pbkdf2_sha256" and hmac.compare_digest(check,digest)
    except Exception: return False
