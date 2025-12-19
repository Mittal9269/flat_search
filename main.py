"""
Main script for automated flat search.
Coordinates Reddit scraping with scheduling support.
"""

import schedule
import time
import signal
import sys
from datetime import datetime

from scrapers import RedditScraper, FacebookScraper
from utils import PostStorage, logger
from config.config import REDDIT_SEARCH_INTERVAL, FACEBOOK_SEARCH_INTERVAL, FACEBOOK_GROUPS


class FlatSearchBot:
    """
    Main bot coordinator for flat searching across platforms.
    Extensible design allows easy addition of new scrapers (e.g., Facebook).
    """
    
    def __init__(self, enable_facebook: bool = False):
        """
        Initialize the bot with scrapers and storage.
        
        Args:
            enable_facebook: Enable Facebook scraping (requires credentials)
        """
        self.storage = PostStorage()
        self.reddit_scraper = RedditScraper()
        self.facebook_scraper = None
        self.enable_facebook = enable_facebook
        self.enable_reddit = True  # Can be disabled with --facebook-only
        self.is_running = True
        
        # Initialize Facebook scraper if enabled
        if self.enable_facebook and FACEBOOK_GROUPS:
            try:
                self.facebook_scraper = FacebookScraper(headless=True)
                logger.info("✅ Facebook scraper initialized")
            except Exception as e:
                logger.warning(f"⚠️  Facebook scraper initialization failed: {str(e)}")
                self.enable_facebook = False
        elif self.enable_facebook and not FACEBOOK_GROUPS:
            logger.warning("⚠️  Facebook enabled but no groups configured. Disabling Facebook scraping.")
            self.enable_facebook = False
        
        # Register signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
    
    def _signal_handler(self, signum, frame):
        """Handle shutdown signals gracefully."""
        logger.info("\n🛑 Shutdown signal received. Stopping bot...")
        
        # Close Facebook browser if active
        if self.facebook_scraper:
            try:
                self.facebook_scraper.close()
            except:
                pass
        
        self.is_running = False
        self._print_statistics()
        sys.exit(0)
    
    def search_reddit(self):
        """
        Execute Reddit search and store new posts.
        Called on schedule.
        """
        if not self.enable_reddit:
            return
        
        try:
            logger.info("=" * 60)
            logger.info(f"🕐 Reddit Search - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            logger.info("=" * 60)
            
            # Get posts from Reddit
            posts = self.reddit_scraper.search_all_subreddits()
            
            # Store new posts
            new_posts_count = 0
            for post in posts:
                if self.storage.add_post(post):
                    new_posts_count += 1
                    self._display_post(post)
            
            if new_posts_count > 0:
                logger.info(f"💾 Saved {new_posts_count} new post(s) to storage")
            else:
                logger.info("ℹ️  All posts were duplicates (already seen)")
            
            logger.info("=" * 60 + "\n")
            
        except Exception as e:
            logger.error(f"❌ Error in Reddit search: {str(e)}")
    
    def search_facebook(self):
        """
        Execute Facebook search and store new posts.
        Called on schedule.
        """
        if not self.enable_facebook:
            return
        
        try:
            logger.info("=" * 60)
            logger.info(f"🕐 Facebook Search - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            logger.info("=" * 60)
            
            # Get posts from Facebook
            posts = self.facebook_scraper.search_all_groups()
            
            # Store new posts
            new_posts_count = 0
            for post in posts:
                if self.storage.add_post(post):
                    new_posts_count += 1
                    self._display_post(post)
            
            if new_posts_count > 0:
                logger.info(f"💾 Saved {new_posts_count} new post(s) to storage")
            else:
                logger.info("ℹ️  All posts were duplicates (already seen)")
            
            logger.info("=" * 60 + "\n")
            
        except Exception as e:
            logger.error(f"❌ Error in Facebook search: {str(e)}")
    
    def _display_post(self, post: dict):
        """
        Display post details in a formatted way.
        
        Args:
            post: Post dictionary
        """
        print(f"\n{'='*60}")
        print(f"📍 Location: {post['location']}")
        print(f"📝 Title: {post['title']}")
        print(f"🔗 URL: {post['url']}")
        print(f"📱 Platform: {post['platform']} (r/{post.get('subreddit', 'N/A')})")
        print(f"👤 Author: {post.get('author', 'Unknown')}")
        if post.get('selftext'):
            print(f"📄 Preview: {post['selftext'][:100]}...")
        print(f"{'='*60}\n")
    
    def _print_statistics(self):
        """Print summary statistics."""
        stats = self.storage.get_statistics()
        
        print("\n" + "=" * 60)
        print("📊 SUMMARY STATISTICS")
        print("=" * 60)
        print(f"Total posts found: {stats['total_posts']}")
        
        if stats['by_platform']:
            print("\nBy Platform:")
            for platform, count in stats['by_platform'].items():
                print(f"  {platform}: {count}")
        
        if stats['by_location']:
            print("\nBy Location:")
            for location, count in stats['by_location'].items():
                print(f"  {location}: {count}")
        
        print("=" * 60 + "\n")
    
    def run_once(self, include_facebook: bool = None):
        """
        Run a single search cycle (useful for testing).
        
        Args:
            include_facebook: Override enable_facebook setting for this run
        """
        logger.info("🚀 Running single search cycle...")
        
        # Reddit search
        self.search_reddit()
        
        # Facebook search (if enabled)
        if (include_facebook is not None and include_facebook) or (include_facebook is None and self.enable_facebook):
            self.search_facebook()
        
        self._print_statistics()
    
    def run_scheduled(self):
        """
        Run the bot with scheduled searches.
        Reddit: Every hour
        Facebook: Every 10 minutes (if enabled)
        """
        logger.info("🤖 Flat Search Bot Started")
        
        if self.enable_reddit:
            logger.info(f"📅 Reddit search interval: Every {REDDIT_SEARCH_INTERVAL} minutes")
        else:
            logger.info("ℹ️  Reddit scraping disabled (--facebook-only mode)")
        
        if self.enable_facebook:
            logger.info(f"📘 Facebook search interval: Every {FACEBOOK_SEARCH_INTERVAL} minutes")
            logger.info(f"📘 Monitoring {len(FACEBOOK_GROUPS)} Facebook group(s)")
        else:
            logger.info("ℹ️  Facebook scraping disabled (not configured)")
        
        logger.info("🔄 Press Ctrl+C to stop\n")
        
        # Run immediately on start
        if self.enable_reddit:
            self.search_reddit()
        if self.enable_facebook:
            self.search_facebook()
        
        # Schedule Reddit searches (if enabled)
        if self.enable_reddit:
            schedule.every(REDDIT_SEARCH_INTERVAL).minutes.do(self.search_reddit)
        
        # Schedule Facebook searches (if enabled)
        if self.enable_facebook:
            schedule.every(FACEBOOK_SEARCH_INTERVAL).minutes.do(self.search_facebook)
        
        # Main loop
        while self.is_running:
            schedule.run_pending()
            time.sleep(1)


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Bangalore Flat Search Bot')
    parser.add_argument('--once', action='store_true', help='Run once and exit')
    parser.add_argument('--facebook', action='store_true', help='Enable Facebook scraping')
    parser.add_argument('--reddit-only', action='store_true', help='Search Reddit only')
    parser.add_argument('--facebook-only', action='store_true', help='Search Facebook only (skip Reddit)')
    
    args = parser.parse_args()
    
    # Determine if Facebook should be enabled
    enable_facebook = (args.facebook or args.facebook_only) and not args.reddit_only
    
    bot = FlatSearchBot(enable_facebook=enable_facebook)
    
    if args.once:
        # For single run, respect facebook-only flag
        if args.facebook_only:
            logger.info("🔵 Running Facebook-only search...")
            bot.search_facebook()
        elif args.reddit_only:
            logger.info("🔴 Running Reddit-only search...")
            bot.search_reddit()
        else:
            bot.run_once(include_facebook=enable_facebook)
    else:
        # For continuous run
        if args.facebook_only:
            logger.info("🔵 Starting Facebook-only monitoring...")
            # Modify bot to skip Reddit
            bot.enable_reddit = False
        bot.run_scheduled()


if __name__ == "__main__":
    main()
