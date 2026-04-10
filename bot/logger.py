import logging

def setup_logger():
    logger = logging.getLogger("bot")

    logger.setLevel(logging.INFO)

    handler = logging.FileHandler("bot.log", encoding="utf-8")

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    handler.setFormatter(formatter)

    logger.addHandler(handler)

    return logger