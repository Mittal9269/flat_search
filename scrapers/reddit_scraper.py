"""
Reddit scraper using PRAW (Python Reddit API Wrapper).
Searches specified subreddits for housing posts in target locations.
"""

import praw
from typing import List, Dict, Optional
import re
from datetime import datetime, timedelta

from config.config import (
    REDDIT_CONFIG,
    REDDIT_SUBREDDITS,
    TARGET_LOCATIONS,
    HOUSING_KEYWORDS,
    EXCLUSION_KEYWORDS,
)
from utils import logger, log_search_start, log_posts_found, log_error, log_post_details


class RedditScraper:
    """
    Reddit scraper for finding flat/housing posts in specific Bangalore locations.
    """
    
    def __init__(self):
        """Initialize Reddit scraper with PRAW authentication."""
        self.reddit = None
        self.authenticate()
    
    def authenticate(self):
        """
        Authenticate with Reddit API using credentials from config.
        
        Raises:
            ValueError: If credentials are missing or invalid
        """
        try:
            self.reddit = praw.Reddit(
                client_id=REDDIT_CONFIG["client_id"],
                client_secret=REDDIT_CONFIG["client_secret"],
                user_agent=REDDIT_CONFIG["user_agent"],
            )
            
            # Test authentication by accessing a read-only endpoint
            _ = self.reddit.user.me()
            logger.info("✅ Successfully authenticated with Reddit API")
            
        except Exception as e:
            logger.error(f"❌ Failed to authenticate with Reddit: {str(e)}")
            raise ValueError(
                "Reddit authentication failed. Please check your credentials in .env file"
            )
    
    def _contains_location(self, text: str) -> Optional[str]:
        """
        Check if text contains any of the target locations.
        
        Args:
            text: Text to search (post title or selftext)
        
        Returns:
            The matched location name, or None if no match
        """
        if not text:
            return None
        
        text_lower = text.lower()
        
        for location in TARGET_LOCATIONS:
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(location) + r'\b'
            if re.search(pattern, text_lower):
                # Return the canonical location name
                if 'indra' in location or 'indira' in location:
                    return "Indranagar"
                elif 'murugesh' in location or 'murukesh' in location:
                    return "Murugeshpalya"
                elif 'domlur' in location or 'domblur' in location:
                    return "Domlur"
        
        return None
    
    def _contains_housing_keywords(self, text: str) -> bool:
        """
        Check if text contains housing-related keywords.
        
        Args:
            text: Text to search
        
        Returns:
            True if housing keywords are found
        """
        if not text:
            return False
        
        text_lower = text.lower()
        
        for keyword in HOUSING_KEYWORDS:
            if keyword in text_lower:
                return True
        
        return False
    
    def _contains_exclusion_keywords(self, text: str) -> bool:
        """
        Check if text contains exclusion keywords (e.g., female only).
        
        Args:
            text: Text to search
        
        Returns:
            True if exclusion keywords are found (post should be filtered out)
        """
        if not text:
            return False
        
        text_lower = text.lower()
        
        for keyword in EXCLUSION_KEYWORDS:
            if keyword in text_lower:
                return True
        
        return False
    
    def _is_relevant_post(self, post) -> tuple[bool, Optional[str]]:
        """
        Determine if a post is relevant (contains location + housing keywords, excludes female-only).
        
        Args:
            post: PRAW Submission object
        
        Returns:
            Tuple of (is_relevant, location_name)
        """
        # Combine title and selftext for searching
        full_text = f"{post.title} {post.selftext}"
        
        # Check for location
        location = self._contains_location(full_text)
        if not location:
            return False, None
        
        # Check for housing keywords
        has_housing_keywords = self._contains_housing_keywords(full_text)
        if not has_housing_keywords:
            return False, None
        
        # Check for exclusion keywords (female only, etc.)
        has_exclusion = self._contains_exclusion_keywords(full_text)
        if has_exclusion:
            return False, None
        
        return True, location
    
    def search_subreddit(
        self,
        subreddit_name: str,
        time_filter: str = "day",
        limit: int = 100
    ) -> List[Dict]:
        """
        Search a specific subreddit for relevant posts.
        
        Args:
            subreddit_name: Name of the subreddit (without 'r/')
            time_filter: Time filter ('hour', 'day', 'week', 'month', 'year', 'all')
            limit: Maximum number of posts to check
        
        Returns:
            List of dictionaries containing post information
        """
        found_posts = []
        
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            
            # Search new posts (most recent first)
            for post in subreddit.new(limit=limit):
                is_relevant, location = self._is_relevant_post(post)
                
                if is_relevant:
                    post_data = {
                        'url': f"https://reddit.com{post.permalink}",
                        'title': post.title,
                        'subreddit': subreddit_name,
                        'platform': 'Reddit',
                        'location': location,
                        'created_utc': datetime.fromtimestamp(post.created_utc).isoformat(),
                        'author': str(post.author) if post.author else '[deleted]',
                        'selftext': post.selftext[:200] if post.selftext else '',  # First 200 chars
                    }
                    
                    found_posts.append(post_data)
                    log_post_details(post_data['url'], post_data['title'], location)
            
        except Exception as e:
            log_error(f"Reddit/r/{subreddit_name}", e)
        
        return found_posts
    
    def search_all_subreddits(self) -> List[Dict]:
        """
        Search all configured subreddits for relevant posts.
        
        Returns:
            List of all found posts across all subreddits
        """
        log_search_start("Reddit", REDDIT_SUBREDDITS)
        
        all_posts = []
        
        for subreddit_name in REDDIT_SUBREDDITS:
            posts = self.search_subreddit(subreddit_name)
            all_posts.extend(posts)
        
        log_posts_found("Reddit", len(all_posts))
        
        return all_posts
    
    def get_post_links(self) -> List[str]:
        """
        Convenience method to get just the URLs of found posts.
        
        Returns:
            List of post URLs
        """
        posts = self.search_all_subreddits()
        return [post['url'] for post in posts]


# Example usage
if __name__ == "__main__":
    scraper = RedditScraper()
    posts = scraper.search_all_subreddits()
    
    print(f"\nFound {len(posts)} relevant posts:")
    for post in posts:
        print(f"  📍 {post['location']}: {post['title'][:50]}...")
        print(f"     {post['url']}\n")
