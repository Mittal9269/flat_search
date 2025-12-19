#!/usr/bin/env python3
"""
Demo script to test Reddit scraper without full setup.
Shows how the location filtering and keyword detection works.
"""

from scrapers.reddit_scraper import RedditScraper
from utils.storage import PostStorage
from utils.logger import logger

def demo_location_detection():
    """Demo: Show how location detection works."""
    print("\n" + "="*60)
    print("🧪 DEMO: Location Detection")
    print("="*60 + "\n")
    
    # Demo without requiring Reddit authentication
    from config.config import TARGET_LOCATIONS, HOUSING_KEYWORDS
    import re
    
    def check_location(text):
        """Check if text contains target location."""
        text_lower = text.lower()
        for location in TARGET_LOCATIONS:
            pattern = r'\b' + re.escape(location) + r'\b'
            if re.search(pattern, text_lower):
                if 'indra' in location or 'indira' in location:
                    return "Indranagar"
                elif 'murugesh' in location or 'murukesh' in location:
                    return "Murugeshpalya"
                elif 'domlur' in location or 'domblur' in location:
                    return "Domlur"
        return None
    
    def check_keywords(text):
        """Check if text contains housing keywords."""
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in HOUSING_KEYWORDS)
    
    # Test posts with different location mentions
    test_posts = [
        "Looking for 2BHK in Indranagar",
        "Flat available near Murugeshpalya metro",
        "Domlur area - need roommate for 3BHK",
        "Koramangala flat available",  # Should NOT match
        "indira nagar apartment for rent",  # Common misspelling - should match
    ]
    
    for text in test_posts:
        location = check_location(text)
        has_keywords = check_keywords(text)
        
        status = "✅ MATCH" if (location and has_keywords) else "❌ NO MATCH"
        print(f"{status}: '{text}'")
        if location:
            print(f"        → Location: {location}")
        if has_keywords:
            print(f"        → Housing keywords found")
        print()



def demo_storage_system():
    """Demo: Show how storage and deduplication works."""
    print("\n" + "="*60)
    print("🧪 DEMO: Storage & Deduplication")
    print("="*60 + "\n")
    
    # Create a temporary storage instance
    storage = PostStorage()
    
    # Simulated posts
    post1 = {
        'url': 'https://reddit.com/r/bangalore/test1',
        'title': 'Looking for flat in Indranagar',
        'platform': 'Reddit',
        'location': 'Indranagar',
        'subreddit': 'bangalore',
    }
    
    post2 = {
        'url': 'https://reddit.com/r/bangalore/test2',
        'title': 'Roommate needed in Domlur',
        'platform': 'Reddit',
        'location': 'Domlur',
        'subreddit': 'bangalore',
    }
    
    # Try adding posts
    print("Adding post 1...")
    added1 = storage.add_post(post1)
    print(f"  Result: {'✅ Added (new)' if added1 else '⚠️  Skipped (duplicate)'}\n")
    
    print("Adding post 2...")
    added2 = storage.add_post(post2)
    print(f"  Result: {'✅ Added (new)' if added2 else '⚠️  Skipped (duplicate)'}\n")
    
    print("Trying to add post 1 again...")
    added3 = storage.add_post(post1)
    print(f"  Result: {'✅ Added (new)' if added3 else '⚠️  Skipped (duplicate)'}\n")
    
    # Show statistics
    stats = storage.get_statistics()
    print("\n📊 Storage Statistics:")
    print(f"  Total posts: {stats['total_posts']}")
    print(f"  By location: {stats['by_location']}")


def demo_output_format():
    """Demo: Show how posts will be displayed."""
    print("\n" + "="*60)
    print("🧪 DEMO: Output Format")
    print("="*60 + "\n")
    
    example_post = {
        'url': 'https://reddit.com/r/bangalore/comments/abc123/looking_for_2bhk',
        'title': 'Looking for 2BHK flat in Indranagar near metro',
        'platform': 'Reddit',
        'location': 'Indranagar',
        'subreddit': 'bangalore',
        'author': 'example_user',
        'selftext': 'Hi everyone, I am looking for a 2BHK apartment in Indranagar, preferably near the metro station. Budget is 25k. Please DM if you have any leads!',
        'created_utc': '2024-12-19T10:30:00',
    }
    
    print("="*60)
    print(f"📍 Location: {example_post['location']}")
    print(f"📝 Title: {example_post['title']}")
    print(f"🔗 URL: {example_post['url']}")
    print(f"📱 Platform: {example_post['platform']} (r/{example_post['subreddit']})")
    print(f"👤 Author: {example_post['author']}")
    print(f"📄 Preview: {example_post['selftext'][:100]}...")
    print(f"🕐 Posted: {example_post['created_utc']}")
    print("="*60)


def main():
    """Run all demos."""
    print("\n" + "🏠 BANGALORE FLAT SEARCH BOT - DEMO MODE " + "\n")
    print("This demo shows how the bot works WITHOUT requiring Reddit credentials.\n")
    
    try:
        demo_location_detection()
        demo_storage_system()
        demo_output_format()
        
        print("\n" + "="*60)
        print("✅ DEMO COMPLETE")
        print("="*60)
        print("\nKey Features Demonstrated:")
        print("  ✅ Location detection (including misspellings)")
        print("  ✅ Housing keyword filtering")
        print("  ✅ Duplicate prevention")
        print("  ✅ Rich output formatting")
        print("\nTo use the actual bot:")
        print("  1. Get Reddit API credentials")
        print("  2. Run: ./setup.sh")
        print("  3. Run: python3 main.py --once")
        print()
        
    except Exception as e:
        logger.error(f"Demo error: {e}")
        print("\n⚠️  Note: Some demos require Reddit authentication.")
        print("Run ./setup.sh to configure your credentials first.")


if __name__ == "__main__":
    main()
