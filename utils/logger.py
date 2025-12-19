"""
Logging utilities for flat search script.
Provides structured logging to both console and file.
"""

import logging
import sys
from pathlib import Path
from datetime import datetime
from config.config import LOG_FILE_PATH


def setup_logger(name: str = "flat_search") -> logging.Logger:
    """
    Setup and configure logger with both file and console handlers.
    
    Args:
        name: Logger name
    
    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    # Avoid duplicate handlers if logger already exists
    if logger.handlers:
        return logger
    
    # Create formatters
    file_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    
    console_formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%H:%M:%S"
    )
    
    # File handler (rotating)
    file_handler = logging.FileHandler(LOG_FILE_PATH)
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(file_formatter)
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(console_formatter)
    
    # Add handlers
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger


# Global logger instance
logger = setup_logger()


def log_search_start(platform: str, subreddits: list = None):
    """Log the start of a search operation."""
    if subreddits:
        logger.info(f"🔍 Starting {platform} search on: {', '.join(subreddits)}")
    else:
        logger.info(f"🔍 Starting {platform} search")


def log_posts_found(platform: str, count: int):
    """Log the number of posts found."""
    if count > 0:
        logger.info(f"✅ Found {count} new post(s) on {platform}")
    else:
        logger.info(f"ℹ️  No new posts found on {platform}")


def log_error(platform: str, error: Exception):
    """Log an error that occurred during scraping."""
    logger.error(f"❌ Error searching {platform}: {str(error)}")


def log_post_details(post_url: str, title: str, location: str):
    """Log details of a found post."""
    logger.info(f"📍 {location}: {title[:50]}... | {post_url}")
