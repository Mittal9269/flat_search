"""
Data storage and deduplication utilities.
Manages saving found posts and preventing duplicates.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
from config.config import POSTS_JSON_PATH


class PostStorage:
    """Manages storage and retrieval of found posts."""
    
    def __init__(self, storage_path: Path = POSTS_JSON_PATH):
        """
        Initialize storage.
        
        Args:
            storage_path: Path to JSON file for storing posts
        """
        self.storage_path = storage_path
        self.posts = self._load_posts()
    
    def _load_posts(self) -> Dict[str, dict]:
        """
        Load existing posts from storage.
        
        Returns:
            Dictionary of posts keyed by URL
        """
        if not self.storage_path.exists():
            return {}
        
        try:
            with open(self.storage_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    
    def _save_posts(self):
        """Save posts to storage file."""
        with open(self.storage_path, 'w', encoding='utf-8') as f:
            json.dump(self.posts, f, indent=2, ensure_ascii=False)
    
    def is_duplicate(self, post_url: str) -> bool:
        """
        Check if a post URL has already been stored.
        
        Args:
            post_url: URL of the post
        
        Returns:
            True if post already exists, False otherwise
        """
        return post_url in self.posts
    
    def add_post(self, post_data: dict) -> bool:
        """
        Add a new post to storage if it doesn't already exist.
        
        Args:
            post_data: Dictionary containing post information
                Required keys: 'url', 'title', 'platform', 'location'
        
        Returns:
            True if post was added (new), False if duplicate
        """
        post_url = post_data.get('url')
        
        if not post_url:
            raise ValueError("Post data must contain 'url' field")
        
        if self.is_duplicate(post_url):
            return False
        
        # Add timestamp and save
        post_data['first_seen'] = datetime.now().isoformat()
        self.posts[post_url] = post_data
        self._save_posts()
        
        return True
    
    def get_all_posts(self) -> List[dict]:
        """
        Get all stored posts.
        
        Returns:
            List of all post dictionaries
        """
        return list(self.posts.values())
    
    def get_posts_by_platform(self, platform: str) -> List[dict]:
        """
        Get posts from a specific platform.
        
        Args:
            platform: Platform name (e.g., 'Reddit', 'Facebook')
        
        Returns:
            List of posts from the specified platform
        """
        return [
            post for post in self.posts.values()
            if post.get('platform', '').lower() == platform.lower()
        ]
    
    def get_statistics(self) -> dict:
        """
        Get statistics about stored posts.
        
        Returns:
            Dictionary with statistics
        """
        all_posts = self.get_all_posts()
        
        stats = {
            'total_posts': len(all_posts),
            'by_platform': {},
            'by_location': {},
        }
        
        for post in all_posts:
            platform = post.get('platform', 'Unknown')
            location = post.get('location', 'Unknown')
            
            stats['by_platform'][platform] = stats['by_platform'].get(platform, 0) + 1
            stats['by_location'][location] = stats['by_location'].get(location, 0) + 1
        
        return stats
    
    def clear_old_posts(self, days: int = 30):
        """
        Remove posts older than specified days.
        
        Args:
            days: Number of days to keep posts
        """
        from datetime import timedelta
        
        cutoff = datetime.now() - timedelta(days=days)
        
        posts_to_remove = []
        for url, post in self.posts.items():
            first_seen = datetime.fromisoformat(post['first_seen'])
            if first_seen < cutoff:
                posts_to_remove.append(url)
        
        for url in posts_to_remove:
            del self.posts[url]
        
        if posts_to_remove:
            self._save_posts()
        
        return len(posts_to_remove)
