# app.py
import time

log_file = "/app/data/log.txt"

while True:
    with open(log_file, "a") as f:
        f.write("Container is running!\n")
    print("Container is running! Check log.txt in /app/data")
    time.sleep(5)

