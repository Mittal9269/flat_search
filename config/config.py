"""
Configuration management for flat search script.
Loads environment variables and defines search parameters.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project paths
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

# Create directories if they don't exist
DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Reddit configuration
REDDIT_CONFIG = {
    "client_id": os.getenv("REDDIT_CLIENT_ID"),
    "client_secret": os.getenv("REDDIT_CLIENT_SECRET"),
    "user_agent": os.getenv("REDDIT_USER_AGENT", "bangalore-flat-finder/1.0"),
}

# Subreddits to monitor
REDDIT_SUBREDDITS = [
    sub.strip() for sub in os.getenv("REDDIT_SUBREDDITS", "bangalore").split(",")
]

# Facebook configuration
FACEBOOK_CONFIG = {
    "email": os.getenv("FACEBOOK_EMAIL"),
    "password": os.getenv("FACEBOOK_PASSWORD"),
}

# Facebook groups to monitor (full URLs)
FACEBOOK_GROUPS = [
    group.strip()
    for group in os.getenv("FACEBOOK_GROUPS", "").split(",")
    if group.strip()
]

# Target locations in Bangalore
TARGET_LOCATIONS = [
    "indranagar",
    "indiranagar",  # Common misspelling
    "murugeshpalya",
    "murukeshpalya",  # User's spelling
    "murugesh palya",
    "domlur",
    "domblur",  # Common misspelling
]

# Housing-related keywords
HOUSING_KEYWORDS = [
    "flat",
    "apartment",
    "room",
    "roommate",
    "flatmate",
    "pg",
    "rent",
    "lease",
    "accommodation",
    "looking for",
    "need",
    "searching",
    "2bhk",
    "1bhk",
    "3bhk",
    "1rk",
]

# Gender exclusion keywords (to filter out female-only posts)
EXCLUSION_KEYWORDS = [
    "female only",
    "females only",
    "girls only",
    "girl only",
    "ladies only",
    "lady only",
    "women only",
    "woman only",
    "for girls",
    "for females",
    "for ladies",
    "for women",
]

# Search intervals (in minutes)
REDDIT_SEARCH_INTERVAL = 60  # 1 hour
FACEBOOK_SEARCH_INTERVAL = 10  # 10 minutes

# Data storage
POSTS_JSON_PATH = DATA_DIR / "found_posts.json"
LOG_FILE_PATH = LOGS_DIR / "flat_search.log"


def validate_config():
    """Validate that required configuration is present."""
    errors = []
    
    if not REDDIT_CONFIG["client_id"]:
        errors.append("REDDIT_CLIENT_ID is not set in .env file")
    
    if not REDDIT_CONFIG["client_secret"]:
        errors.append("REDDIT_CLIENT_SECRET is not set in .env file")
    
    if errors:
        raise ValueError(
            "Configuration errors:\n" + "\n".join(f"- {error}" for error in errors)
        )
    
    return True


def validate_facebook_config():
    """Validate Facebook configuration (optional, for Phase 2)."""
    errors = []
    
    if not FACEBOOK_CONFIG["email"]:
        errors.append("FACEBOOK_EMAIL is not set in .env file")
    
    if not FACEBOOK_CONFIG["password"]:
        errors.append("FACEBOOK_PASSWORD is not set in .env file")
    
    if not FACEBOOK_GROUPS:
        errors.append("FACEBOOK_GROUPS is not set in .env file")
    
    if errors:
        raise ValueError(
            "Facebook configuration errors:\n" + "\n".join(f"- {error}" for error in errors)
        )
    
    return True


# Validate on import
if __name__ != "__main__":
    try:
        validate_config()
    except ValueError as e:
        print(f"⚠️  Configuration Warning: {e}")
        print("Please copy .env.example to .env and fill in your credentials.")
