import uuid
import logging

def generate_fake_alerts(count=10):
    for _ in range(count):
        correlation_id = str(uuid.uuid4())
        logging.warning(f"Simulated suspicious activity - Correlation ID: {correlation_id}")

generate_fake_alerts(100)
