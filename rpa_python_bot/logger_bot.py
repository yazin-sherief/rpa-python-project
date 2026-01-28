import logging

logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Bot started")
logging.info("Excel read successfully")
logging.info("Validation completed")

print("Logs written successfully 📝")
