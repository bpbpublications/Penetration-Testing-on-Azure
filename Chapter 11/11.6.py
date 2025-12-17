from cryptography.fernet import Fernet
# Generate new keys
old_key = Fernet.generate_key()
new_key = Fernet.generate_key()
# Assume we encrypted some data with the old key
f_old = Fernet(old_key)
data = b"Sensitive user information"
encrypted_data = f_old.encrypt(data)
# Now, switch to using the new key for future encryption
f_new = Fernet(new_key)
# Data encrypted with the old key can still be decrypted
decrypted_data = f_old.decrypt(encrypted_data)
