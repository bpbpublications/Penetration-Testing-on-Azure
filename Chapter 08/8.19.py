import logging

logging.basicConfig(filename="recovery.log", level=logging.INFO)
def log_activity(action, user):
    logging.info(f"Action: {action}, User: {user}")
    print(f"Logged: {action} by {user}")
log_activity("Backup restoration", "admin")
