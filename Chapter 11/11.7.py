import datetime
class ManagedKey:
    def __init__(self, key, expiry_date):
        self.key = key
        self.expiry_date = expiry_date
    def is_expired(self):
        return datetime.datetime.utcnow() > self.expiry_date
# Example usage
key = Fernet.generate_key()
expiry = datetime.datetime.utcnow() + datetime.timedelta(days=30)
managed_key = ManagedKey(key, expiry)
if managed_key.is_expired():
    raise ValueError("This key is expired and should not be used.")
