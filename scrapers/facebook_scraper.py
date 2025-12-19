"""
Facebook scraper using Selenium for web automation.
Searches specified Facebook groups for housing posts in target locations.

Note: Facebook deprecated their Groups API in April 2024, so we use web scraping as an alternative.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
import re
from typing import List, Dict, Optional
from datetime import datetime
from bs4 import BeautifulSoup

from config.config import (
    FACEBOOK_CONFIG,
    FACEBOOK_GROUPS,
    TARGET_LOCATIONS,
    HOUSING_KEYWORDS,
    EXCLUSION_KEYWORDS,
)
from utils import logger, log_search_start, log_posts_found, log_error, log_post_details


class FacebookScraper:
    """
    Facebook scraper for finding flat/housing posts in specific Bangalore locations.
    Uses Selenium for browser automation since Facebook's Groups API is deprecated.
    """
    
    def __init__(self, headless: bool = True):
        """
        Initialize Facebook scraper.
        
        Args:
            headless: Run browser in headless mode (no GUI)
        """
        self.driver = None
        self.headless = headless
        self.is_logged_in = False
    
    def setup_driver(self):
        """
        Set up Chrome WebDriver with appropriate options.
        """
        try:
            chrome_options = Options()
            
            if self.headless:
                chrome_options.add_argument("--headless=new")
            
            # Additional options for stability
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_argument("--no-sandbox")
            chrome_options.add_argument("--disable-dev-shm-usage")
            chrome_options.add_argument("--disable-gpu")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)
            
            # Set a realistic user agent
            chrome_options.add_argument(
                "user-agent=Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            )
            
            # Install and set up ChromeDriver
            # For Mac ARM, we need to be more explicit about the driver path
            try:
                from selenium.webdriver.chrome.service import Service as ChromeService
                driver_path = ChromeDriverManager().install()
                
                # Fix for Mac ARM: find the actual chromedriver executable
                import os
                if os.path.isdir(driver_path):
                    # It downloaded a directory, find the chromedriver inside
                    for root, dirs, files in os.walk(driver_path):
                        if 'chromedriver' in files:
                            driver_path = os.path.join(root, 'chromedriver')
                            break
                
                service = ChromeService(executable_path=driver_path)
                self.driver = webdriver.Chrome(service=service, options=chrome_options)
            except Exception as e:
                logger.error(f"ChromeDriverManager failed: {e}")
                # Fallback: try without explicit service
                self.driver = webdriver.Chrome(options=chrome_options)
            
            # Set implicit wait
            self.driver.implicitly_wait(10)
            
            logger.info("✅  Chrome WebDriver initialized successfully")
            
        except Exception as e:
            logger.error(f"❌ Failed to initialize WebDriver: {str(e)}")
            raise ValueError("WebDriver initialization failed")
    
    def login_to_facebook(self):
        """
        Log into Facebook using credentials from config.
        
        Raises:
            ValueError: If login fails or credentials are invalid
        """
        if self.is_logged_in:
            return
        
        try:
            logger.info("🔐 Logging into Facebook...")
            
            # Navigate to Facebook
            self.driver.get("https://www.facebook.com")
            time.sleep(2)
            
            # Find and fill email
            email_input = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "email"))
            )
            email_input.send_keys(FACEBOOK_CONFIG["email"])
            
            # Find and fill password
            password_input = self.driver.find_element(By.ID, "pass")
            password_input.send_keys(FACEBOOK_CONFIG["password"])
            
            # Click login button
            password_input.send_keys(Keys.RETURN)
            
            # Wait for login to complete (wait for home feed or groups)
            time.sleep(5)
            
            # Check if login was successful
            if "login" in self.driver.current_url.lower():
                raise ValueError("Facebook login failed - check your credentials")
            
            self.is_logged_in = True
            logger.info("✅ Successfully logged into Facebook")
            
        except TimeoutException:
            logger.error("❌ Facebook login timeout - elements not found")
            raise ValueError("Facebook login timeout")
        except Exception as e:
            logger.error(f"❌ Facebook login failed: {str(e)}")
            raise ValueError(f"Facebook login failed: {str(e)}")
    
    def _contains_location(self, text: str) -> Optional[str]:
        """
        Check if text contains any of the target locations.
        
        Args:
            text: Text to search
        
        Returns:
            The matched location name, or None if no match
        """
        if not text:
            return None
        
        text_lower = text.lower()
        
        for location in TARGET_LOCATIONS:
            pattern = r'\b' + re.escape(location) + r'\b'
            if re.search(pattern, text_lower):
                # Return canonical location name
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
        return any(keyword in text_lower for keyword in HOUSING_KEYWORDS)
    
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
        return any(keyword in text_lower for keyword in EXCLUSION_KEYWORDS)
    
    def search_group(self, group_url: str, scroll_count: int = 150) -> List[Dict]:
        """
        Search a specific Facebook group for relevant posts.
        
        Args:
            group_url: Full URL to the Facebook group
            scroll_count: Number of times to scroll down (default 150 for very active groups)
        
        Returns:
            List of dictionaries containing post information
        """
        found_posts = []
        
        try:
            logger.info(f"🔍 Searching group: {group_url}")
            
            # Navigate to group
            self.driver.get(group_url)
            time.sleep(3)
            
            # Scroll to load more posts (takes ~2.5 minutes for 150 scrolls)
            logger.info(f"   Loading posts (scrolling {scroll_count} times)...")
            for i in range(scroll_count):
                self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(1)  # Reduced from 2s to 1s for speed
                
                # Show progress every 25 scrolls
                if (i + 1) % 25 == 0:
                    progress = int((i + 1) / scroll_count * 100)
                    logger.info(f"   Progress: {progress}% ({i+1}/{scroll_count})")
            
            logger.info(f"   Finished scrolling. Analyzing posts...")
            
            # Get page source and parse with BeautifulSoup
            soup = BeautifulSoup(self.driver.page_source, 'html.parser')
            
            # Find all post containers (Facebook's structure changes frequently)
            # This is a simplified approach - may need adjustments based on Facebook's current HTML
            posts = soup.find_all('div', {'role': 'article'}) or soup.find_all('div', {'data-pagelet': re.compile('FeedUnit')})
            
            logger.info(f"   Found {len(posts)} potential posts to analyze")
            
            for post in posts:
                try:
                    # Extract text content
                    post_text = post.get_text(separator=' ', strip=True)
                    
                    # Check for location
                    location = self._contains_location(post_text)
                    if not location:
                        continue
                    
                    # Check for housing keywords
                    if not self._contains_housing_keywords(post_text):
                        continue
                    
                    # Check for exclusion keywords (female only, etc.)
                    if self._contains_exclusion_keywords(post_text):
                        continue
                    
                    # Try to extract post link
                    # Look for links containing '/groups/' and '/?'
                    links = post.find_all('a', href=True)
                    post_url = None
                    
                    for link in links:
                        href = link['href']
                        if '/groups/' in href and ('permalink' in href or '/?id=' in href):
                            # Clean up the URL
                            if href.startswith('/'):
                                post_url = f"https://www.facebook.com{href}"
                            else:
                                post_url = href
                            break
                    
                    if not post_url:
                        # Fallback: use group URL
                        post_url = group_url
                    
                    #Extract title/preview (first 100 characters of text)
                    title = post_text[:100].strip() + "..." if len(post_text) > 100 else post_text.strip()
                    
                    post_data = {
                        'url': post_url,
                        'title': title,
                        'group_url': group_url,
                        'platform': 'Facebook',
                        'location': location,
                        'created_utc': datetime.now().isoformat(),
                        'author': 'Facebook User',  # Author extraction is complex
                        'selftext': post_text[:200] if post_text else '',
                    }
                    
                    found_posts.append(post_data)
                    log_post_details(post_data['url'], post_data['title'], location)
                    
                except Exception as e:
                    # Skip problematic posts
                    logger.debug(f"Error processing post: {str(e)}")
                    continue
            
        except Exception as e:
            log_error(f"Facebook/{group_url}", e)
        
        return found_posts
    
    def search_all_groups(self) -> List[Dict]:
        """
        Search all configured Facebook groups for relevant posts.
        
        Returns:
            List of all found posts across all groups
        """
        if not self.driver:
            self.setup_driver()
        
        if not self.is_logged_in:
            self.login_to_facebook()
        
        log_search_start("Facebook", [url.split('/')[-1] for url in FACEBOOK_GROUPS])
        
        all_posts = []
        
        for group_url in FACEBOOK_GROUPS:
            posts = self.search_group(group_url)
            all_posts.extend(posts)
            time.sleep(2)  # Pause between groups to avoid rate limiting
        
        log_posts_found("Facebook", len(all_posts))
        
        return all_posts
    
    def get_post_links(self) -> List[str]:
        """
        Convenience method to get just the URLs of found posts.
        
        Returns:
            List of post URLs
        """
        posts = self.search_all_groups()
        return [post['url'] for post in posts]
    
    def close(self):
        """Close the browser and clean up."""
        if self.driver:
            self.driver.quit()
            logger.info("🔒 Closed Facebook browser session")


# Example usage
if __name__ == "__main__":
    scraper = FacebookScraper(headless=False)  # Set to False to see browser
    
    try:
        posts = scraper.search_all_groups()
        
        print(f"\nFound {len(posts)} relevant posts:")
        for post in posts:
            print(f"  📍 {post['location']}: {post['title'][:50]}...")
            print(f"     {post['url']}\n")
    
    finally:
        scraper.close()
