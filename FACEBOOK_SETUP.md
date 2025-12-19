# Facebook Scraping Setup Guide 📘

## Important Information

> [!WARNING]
> **Facebook Groups API is Deprecated!**
>
> As of April 22, 2024, Facebook completely deprecated their Groups API. This means:
> - No official API access to Facebook groups
> - We use web scraping instead (Selenium browser automation)
> - **Higher risk of being blocked by Facebook**
> - Requires keeping your Facebook login credentials

> [!CAUTION]
> **Security Considerations**:
> - Facebook may block your account if it detects automated activity
> - Use a dedicated Facebook account (not your main account!)
> - Don't run Facebook scraping too frequently
> - Facebook's HTML structure changes regularly - scraper may need updates

---

## Prerequisites

1. **Facebook Account** (preferably a dedicated one for the bot)
2. **Chrome Browser** (installed on your system)
3. **Your Facebook Email and Password**
4. **Facebook Group URLs** you want to monitor

---

## Step-by-Step Setup

### Step 1: Find Facebook Group URLs

1. Go to each Facebook group you want to monitor
2. Copy the full URL from the browser address bar
3. Example: `https://www.facebook.com/groups/12345678901234`

**Popular Bangalore Housing Groups**:
- Search for "Bangalore Flat" on Facebook
- Search for "Bangalore Roommate"
- Search for "Bangalore PG"

### Step 2: Configure Environment Variables

Edit your `.env` file:

```bash
nano .env  # or use any text editor
```

Add these lines:

```bash
# Facebook Credentials
FACEBOOK_EMAIL=your_facebook_email@example.com
FACEBOOK_PASSWORD=your_facebook_password

# Facebook Groups (comma-separated URLs)
FACEBOOK_GROUPS=https://www.facebook.com/groups/123456,https://www.facebook.com/groups/789012
```

**Example**:
```bash
FACEBOOK_EMAIL=flatbot@gmail.com
FACEBOOK_PASSWORD=SecurePassword123

FACEBOOK_GROUPS=https://www.facebook.com/groups/bangaloreflats,https://www.facebook.com/groups/bangaloreroommates
```

### Step 3: Test Facebook Login

Test that the scraper can log in (this will be slower than Reddit):

```bash
python3 -c "from scrapers import FacebookScraper; f = FacebookScraper(headless=False); f.setup_driver(); f.login_to_facebook(); print('Login successful!')"
```

- `headless=False` means you'll see the browser window
- Watch for Facebook's login page
- If it works, you'll see "Login successful!"

---

## Running with Facebook Enabled

### Run Both Reddit and Facebook

```bash
python3 main.py --facebook
```

This will:
- Search Reddit every **1 hour**
- Search Facebook every **10 minutes**

### Run Reddit Only (Default)

```bash
python3 main.py
```

Facebook is disabled by default to avoid accidental account blocking.

### Test Once (Both Platforms)

```bash
python3 main.py --once --facebook
```

---

##How It Works

### Browser Automation

The Facebook scraper:

1. **Opens Chrome** (invisible if headless mode)
2. **Logs into Facebook** with your credentials
3. **Navigates to each group**
4. **Scrolls down** to load posts
5. **Extracts post text**
6. **Filters by location** (Indranagar, Murugeshpalya, Domlur)
7. **Filters by keywords** (flat, apartment, roommate, etc.)
8. **Saves post links**

### Performance

- **Slower than Reddit** (browser automation vs API)
- **Uses more memory** (Chrome browser)
- **May fail occasionally** (Facebook changes their HTML)

---

## Troubleshooting

### "Login failed - check your credentials"

**Causes**:
1. Incorrect email/password
2. Facebook detected automation and blocked login
3. Two-factor authentication enabled

**Solutions**:
1. Double-check credentials in `.env`
2. Try logging in manually to verify account isn't locked
3. Disable 2FA on your dedicated bot account

### "WebDriver initialization failed"

**Cause**: Chrome or ChromeDriver not found

**Solution**: 
```bash
pip3 install --upgrade webdriver-manager
```

### Facebook Blocks Your Account

**Solution**:
1. Use a different account
2. Reduce scraping frequency (increase interval)
3. Add random delays between searches
4. Use headless=False to make it look more human

### Posts Not Being Found

**Possible causes**:
1. Facebook changed their HTML structure
2. Groups require manual approval
3. Posts don't mention target locations

**Solutions**:
1. Check if manual search on Facebook finds posts
2. Make sure you're a member of all groups
3. Adjust keywords in `config/config.py`

### Browser Opens But Nothing Happens

**Cause**: Facebook added a CAPTCHA or security check

**Solution**:
1. Run with `headless=False` to see what's happening
2. Manually solve the CAPTCHA if needed
3. Consider using a well-aged Facebook account

---

## Performance Comparison

| Feature | Reddit (API) | Facebook (Web Scraping) |
|---------|--------------|-------------------------|
| **Speed** | Fast (1-2 seconds) | Slow (10-30 seconds) |
| **Reliability** | High (99%+) | Medium (80-90%) |
| **Memory** | Low (~50MB) | High (~500MB-1GB) |
| **Risk** | None | Account may be blocked |
| **Rate Limits** | 60 req/min | Unknown (use caution) |
| **Maintenance** | Stable API | May break when FB updates |

---

## Best Practices

### ✅ DO:
- Use a dedicated Facebook account
- Start with a small number of groups (2-3)
- Monitor logs for errors
- Test with `--once` first
- Keep headless=True in production

### ❌ DON'T:
- Use your main Facebook account
- Scrape more than 5-6 groups at once
- Run searches more frequently than every 10 minutes
- Share your Facebook credentials
- Ignore error messages in logs

---

## Advanced Configuration

### Adjust Scroll Count

Edit `scrapers/facebook_scraper.py`:

```python
posts = scraper.search_group(group_url, scroll_count=5)  # Default is 3
```

More scrolls = more posts found, but slower and more likely to be detected.

### Change Search Interval

Edit `config/config.py`:

```python
FACEBOOK_SEARCH_INTERVAL = 15  # Change from 10 to 15 minutes
```

### Disable Headless Mode (for Debugging)

Edit `main.py`:

```python
self.facebook_scraper = FacebookScraper(headless=False)
```

---

## Example Output

When Facebook scraping is working:

```
============================================================
🕐 Facebook Search - 2024-12-19 19:30:00
============================================================
🔍 Starting Facebook search
🔍 Searching group: https://www.facebook.com/groups/bangaloreflats
   Scrolling... (1/3)
   Scrolling... (2/3)
   Scrolling... (3/3)
   Found 15 potential posts to analyze
📍 Indranagar: Looking for 2BHK in Indranagar near metro...
   https://www.facebook.com/groups/123/permalink/456/
✅ Found 1 new post(s) on Facebook
💾 Saved 1 new post(s) to storage
============================================================
```

---

## Limitations

1. **No Search Function**: Can't search within groups, only scrolls recent posts
2. **Post Extraction**: May miss some post details (author, exact timestamp)
3. **Group Membership**: You must be a member of private groups
4. **HTML Changes**: Facebook changes their site frequently
5. **Detection Risk**: Facebook may detect and block automation

---

## Need Help?

1. ✅ Check logs in `logs/flat_search.log`
2. ✅ Test with `--facebook --once` first
3. ✅ Make sure you're logged into the groups manually
4. ✅ Try `headless=False` to see what's happening
5. ✅ Verify Chrome is installed: `google-chrome --version`

---

## Summary

Facebook scraping is **less reliable** but **more comprehensive** than Reddit (if you're in active groups). Use it as a supplement to Reddit, not a replacement.

**Recommended Usage**:
- Primary: Reddit (stable, fast, reliable)
- Secondary: Facebook (comprehensive, slower, risky)
