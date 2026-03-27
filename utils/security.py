import bcrypt
import logging

logger = logging.getLogger(__name__)

def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt with proper truncation to 72 bytes.
    """
    try:
        # Truncate to 72 bytes (UTF‑8 encoding)
        password_bytes = password.encode('utf-8')[:72]
        logger.debug(f"Hashing password of length {len(password_bytes)} bytes")
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password_bytes, salt)
        return hashed.decode('utf-8')
    except Exception as e:
        logger.error(f"Error hashing password: {e}")
        raise ValueError(f"Failed to hash password: {e}")

def verify_password(password: str, hashed: str) -> bool:
    """
    Verify a password against a bcrypt hash with proper truncation.
    """
    try:
        password_bytes = password.encode('utf-8')[:72]
        hashed_bytes = hashed.encode('utf-8')
        return bcrypt.checkpw(password_bytes, hashed_bytes)
    except Exception as e:
        logger.error(f"Error verifying password: {e}")
        return False