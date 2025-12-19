# Bangalore Flat Search Bot 🏠

Automated script to monitor Reddit for flat/housing posts in specific Bangalore neighborhoods (Indranagar, Murugeshpalya, Domlur).

## Features ✨

- **Reddit Integration**: Monitors specified subreddits using official Reddit API (PRAW)
- **Facebook Integration**: Searches Facebook groups using Selenium web scraping
- **Location-Based Filtering**: Automatically finds posts mentioning target neighborhoods
- **Smart Keyword Detection**: Filters for housing-related terms (flat, apartment, roommate, etc.)
- **Automated Scheduling**: Searches Reddit every hour, Facebook every 10 minutes
- **Duplicate Prevention**: Tracks previously seen posts to avoid duplicates
- **Extensible Architecture**: Easy to add more platforms or locations

## Prerequisites 📋

- Python 3.8 or higher
- Reddit account (for Reddit API)
- **Optional**: Facebook account (for Facebook scraping)
- **Optional**: Chrome browser (for Facebook scraping)

## Installation 🚀

### 1. Clone or Navigate to the Project

```bash
cd /Users/mayankmittal/Documents/script_files/flat_search
```

### 2. Create Virtual Environment (Recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Get Reddit API Credentials

#### Step-by-Step Guide:

1. **Log in to Reddit**
   - Go to [reddit.com](https://reddit.com)
   - Sign in to your account

2. **Create a Reddit Application**
   - Navigate to [https://www.reddit.com/prefs/apps](https://www.reddit.com/prefs/apps)
   - Scroll down and click **"create app"** or **"create another app"**

3. **Fill Out the Application Form**
   - **Name**: `bangalore-flat-finder` (or any name you prefer)
   - **App Type**: Select **"script"**
   - **Description**: (Optional) "Script to find flats in Bangalore"
   - **About URL**: Leave blank
   - **Redirect URI**: Enter `http://localhost:8080`
   - Click **"create app"**

4. **Get Your Credentials**
   - **Client ID**: The string displayed under your app name (looks random, 14 characters)
   - **Client Secret**: The string next to "secret"
   - **Save these values** - you'll need them in the next step

### 5. Configure Environment Variables

1. **Copy the example file:**
   ```bash
   cp .env.example .env
   ```

2. **Edit the `.env` file:**
   ```bash
   nano .env  # or use any text editor
   ```

3. **Fill in your Reddit credentials:**
   ```
   REDDIT_CLIENT_ID=your_client_id_here
   REDDIT_CLIENT_SECRET=your_client_secret_here
   REDDIT_USER_AGENT=bangalore-flat-finder/1.0
   
   # Subreddits to monitor (comma-separated, without 'r/')
   REDDIT_SUBREDDITS=bangalore,BangaloreHousing,IndianHousing
   ```

4. **Save and close** (Ctrl+X, then Y, then Enter in nano)

### 6. Configure Subreddits and Groups

Edit the `REDDIT_SUBREDDITS` line in your `.env` file to include the subreddits you want to monitor:

```
REDDIT_SUBREDDITS=bangalore,BangaloreHousing,IndianHousing,r4rindia
```

**Optional - Configure Facebook** (see [FACEBOOK_SETUP.md](FACEBOOK_SETUP.md) for full guide):

```
FACEBOOK_EMAIL=your_email@example.com
FACEBOOK_PASSWORD=your_password
FACEBOOK_GROUPS=https://www.facebook.com/groups/123456,https://www.facebook.com/groups/789012
```

**Popular Bangalore housing subreddits:**
- `bangalore` - Main Bangalore subreddit
- `BangaloreHousing` - Dedicated housing subreddit (if exists)
- `IndianHousing` - India-wide housing discussions

## Usage 💻

### Run Continuous Monitoring (Recommended)

**Reddit Only** (default, recommended to start):

```bash
python3 main.py
```

**Reddit + Facebook** (requires Facebook credentials):

```bash
python3 main.py --facebook
```

The bot will:
- Run an initial search immediately
- Schedule Reddit searches every hour
- Schedule Facebook searches every 10 minutes (if `--facebook` flag is used)
- Display found posts in real-time
- Save all posts to `data/found_posts.json`
- Continue running until you press `Ctrl+C`

### Run Single Search (Testing)

**Reddit only**:
```bash
python3 main.py --once
```

**Reddit + Facebook**:
```bash
python3 main.py --once --facebook
```

This is useful for:
- Testing your Reddit credentials
- Testing Facebook scraping
- Verifying the bot finds relevant posts
- Checking the output format

### Stop the Bot

Press `Ctrl+C` to stop the bot gracefully. It will display summary statistics before exiting.

## Output 📊

### Console Output

Found posts are displayed in the console with full details:

```
=============================================================
📍 Location: Indranagar
📝 Title: Looking for 2BHK flat in Indranagar
🔗 URL: https://reddit.com/r/bangalore/comments/xyz123/...
📱 Platform: Reddit (r/bangalore)
👤 Author: username123
📄 Preview: Hi, I'm looking for a 2BHK apartment...
=============================================================
```

### Stored Data

All found posts are saved to `data/found_posts.json` with:
- Post URL (used for deduplication)
- Title
- Location
- Platform and subreddit
- Timestamp
- Author
- Post preview

### Logs

Detailed logs are saved to `logs/flat_search.log` including:
- Search operations
- Found posts
- Errors and warnings
- Timestamps for all events

## Configuration ⚙️

### Target Locations

Edit `config/config.py` to modify target neighborhoods:

```python
TARGET_LOCATIONS = [
    "indranagar",
    "murugeshpalya",
    "domlur",
]
```

### Housing Keywords

Edit `config/config.py` to modify search terms:

```python
HOUSING_KEYWORDS = [
    "flat",
    "apartment",
    "room",
    "roommate",
    # Add more keywords...
]
```

### Search Interval

Edit `config/config.py` to change how often Reddit is searched:

```python
REDDIT_SEARCH_INTERVAL = 60  # minutes (default: 1 hour)
```

## Project Structure 📁

```
flat_search/
├── .env                    # Your credentials (DO NOT COMMIT)
├── .env.example           # Template for credentials
├── .gitignore            # Protects sensitive files
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── main.py             # Main entry point
├── config/
│   └── config.py      # Configuration settings
├── scrapers/
│   └── reddit_scraper.py    # Reddit API integration
├── utils/
│   ├── logger.py           # Logging utilities
│   └── storage.py         # Data storage
├── data/
│   └── found_posts.json   # Saved posts (auto-created)
└── logs/
    └── flat_search.log    # Log file (auto-created)
```

## Facebook Integration 📘

> [!WARNING]
> Facebook Groups API was deprecated in April 2024. We use web scraping instead.

### Quick Start

1. **See Full Setup**: Check [FACEBOOK_SETUP.md](FACEBOOK_SETUP.md) for detailed instructions
2. **Add Credentials**: Edit `.env` with Facebook email/password and group URLs
3. **Test**: Run `python3 main.py --once --facebook`
4. **Enable**: Run `python3 main.py --facebook` for continuous monitoring

### Important Notes

- **Security**: Use a dedicated Facebook account (not your main account)
- **Risk**: Facebook may block automated activity
- **Speed**: Slower than Reddit (browser automation)
- **Reliability**: May break if Facebook changes their HTML structure

---

## Command-Line Options 🎛️

```bash
python3 main.py [OPTIONS]
```

| Option | Description |
|--------|-------------|
| `--once` | Run a single search and exit |
| `--facebook` | Enable Facebook scraping |
| `--reddit-only` | Search Reddit only (default) |

**Examples**:
```bash
python3 main.py                      # Reddit only, continuous
python3 main.py --facebook           # Reddit + Facebook, continuous
python3 main.py --once               # Reddit only, single run
python3 main.py --once --facebook    # Both platforms, single run
```

---

### "Configuration errors: REDDIT_CLIENT_ID is not set"

**Solution**: Make sure you've created a `.env` file and filled in your Reddit credentials. Copy from `.env.example` if needed.

### "Reddit authentication failed"

**Possible causes:**
1. Incorrect client_id or client_secret
2. Missing redirect URI in Reddit app settings
3. Reddit API is down (rare)

**Solution**: Double-check your credentials at [https://www.reddit.com/prefs/apps](https://www.reddit.com/prefs/apps)

### "No posts found"

**Possible causes:**
1. No recent posts in the monitored subreddits
2. Posts don't mention the target locations
3. Subreddit names are incorrect

**Solutions:**
- Test with `--once` to see what's happening
- Check the subreddit names in `.env`
- Try adding more subreddits
- Adjust search keywords in `config/config.py`

### Import errors

**Solution**: Make sure you've activated the virtual environment and installed dependencies:

```bash
source venv/bin/activate
pip install -r requirements.txt
```

## Security Best Practices 🔒

1. **Never commit `.env` file** - It's in `.gitignore` by default
2. **Keep credentials private** - Don't share your client_id/client_secret
3. **Use a dedicated Reddit account** - Consider creating a separate account for the bot
4. **Rotate credentials periodically** - Generate new credentials every few months

## Future Enhancements (Phase 2) 🚀

The codebase is designed to easily add:
- ✅ Facebook group scraping (using Selenium)
- ✅ Email notifications for new posts
- ✅ Webhook integrations (Slack, Discord, etc.)
- ✅ Advanced filtering (price range, BHK type, etc.)
- ✅ Database storage (PostgreSQL, MongoDB)

## Rate Limits ⚡

- **Reddit API**: Generally allows 60 requests per minute
- **Current usage**: ~1-5 requests per hour (well within limits)
- **Protection**: Built-in error handling prevents rate limit issues

## Contributing 🤝

To add new features:

1. **Add a new scraper**: Create `scrapers/facebook_scraper.py`
2. **Update main.py**: Add scheduling for new scraper
3. **Update config**: Add new configuration options
4. **Test thoroughly**: Use `--once` flag for testing

## Support 💬

For issues or questions:
1. Check the troubleshooting section
2. Review log files in `logs/`
3. Test with `--once` flag to debug

## License 📄

This is a personal automation script. Use responsibly and in accordance with Reddit's API Terms of Service.

---

**Last Updated**: December 2024  
**Version**: 1.0.0 (Reddit Integration Complete)
