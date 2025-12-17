import os

expected_processes = ["nginx", "gunicorn", "python"]

for pid in os.listdir('/proc'):
    if pid.isdigit():
        try:
            with open(f"/proc/{pid}/comm", "r") as f:
                process_name = f.read().strip()
                if process_name not in expected_processes:
                    print(f"Unexpected process detected: {process_name}")
        except Exception:
            continue
