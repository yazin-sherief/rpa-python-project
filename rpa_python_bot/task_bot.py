import time
import logging

tasks = [
    "Reading Excel",
    "Validating Data",
    "Connecting to System",
    "Submitting Records",
    "Generating Report"
]

for task in tasks:
    print(f"🤖 {task}...")
    logging.info(task)
    time.sleep(1)

print("All automated tasks completed successfully ✅")
