import hmac
import hashlib

secret_key = b'supersecretkey'
message = b'{"user_id":123,"balance":1000}'

signature = hmac.new(secret_key, message, hashlib.sha256).hexdigest()
print(f"Generated Signature: {signature}")

# Verification
received_signature = signature  # In real testing, this would come from the API response headers
is_valid = hmac.compare_digest(received_signature, hmac.new(secret_key, message, hashlib.sha256).hexdigest())

print(f"Signature valid: {is_valid}")
