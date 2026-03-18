import os
import json
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

def load_config(path=".env"):
    """Load config from environment or .env file"""
    from dotenv import load_dotenv
    load_dotenv(path)
    return os.environ

def save_json(data, path):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
    logger.info(f"Saved {path}")

def load_json(path):
    with open(path) as f:
        return json.load(f)
