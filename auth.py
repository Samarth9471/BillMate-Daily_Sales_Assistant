import hashlib
import getpass

class AuthManager:
    def __init__(self):
        # This is the SHA256 hash for the password "admin123"
        # We store the hash, not the actual password.
        self.stored_hash = "240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9"

    def login(self):
        print("\n" + "="*40)
        print("   SECURITY CHECK REQUIRED")
        print("="*40)
        
        # getpass hides what you type
        password = getpass.getpass("Enter System Password: ")
        
        # Convert typed password to hash
        input_hash = hashlib.sha256(password.encode()).hexdigest()
        
        if input_hash == self.stored_hash:
            print("Access Granted.")
            return True
        else:
            print("Access Denied! Application closing.")
            return False
