# 🚀 Quick Start Guide

## Get Started in 3 Steps

### Step 1: Get Reddit API Credentials (5 minutes)

1. Go to: **[https://www.reddit.com/prefs/apps](https://www.reddit.com/prefs/apps)**
2. Click **"create app"**
3. Fill in:
   - Name: `bangalore-flat-finder`
   - Type: **script** (important!)
   - Redirect URI: `http://localhost:8080`
4. Copy your **Client ID** (under app name) and **Client Secret** (next to "secret")

📖 **Detailed guide**: See [API_KEYS_GUIDE.md](API_KEYS_GUIDE.md)

---

### Step 2: Configure the Bot

Run the setup script:

```bash
./setup.sh
```

It will guide you through:
- Entering your Reddit credentials
- Choosing subreddits to monitor
- Validating your configuration

**Recommended subreddits**: `bangalore,BangaloreHousing,r4rindia`

---

### Step 3: Start Monitoring

**Test first** (single search):
```bash
python3 main.py --once
```

**Start continuous monitoring** (Reddit only, recommended):
```bash
python3 main.py
```

**Enable Facebook scraping** (requires setup):
```bash
python3 main.py --facebook
```

> See [FACEBOOK_SETUP.md](FACEBOOK_SETUP.md) for Facebook configuration.

Press `Ctrl+C` to stop.

---

## 🎯 What You'll Get

The bot will automatically find posts like:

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

All found posts are saved to `data/found_posts.json`.

---

## 📂 Files Overview

| File | Purpose |
|------|---------|
| `setup.sh` | Interactive setup script |
| `main.py` | Main bot (run this) |
| `demo.py` | See how it works without credentials |
| `README.md` | Full documentation |
| `API_KEYS_GUIDE.md` | How to get Reddit API keys |

---

## 🧪 Try the Demo (No Credentials Needed)

See how the bot works without setting up credentials:

```bash
python3 demo.py
```

This shows:
- ✅ Location detection (Indranagar, Murugeshpalya, Domlur)
- ✅ Keyword filtering (flat, apartment, roommate, etc.)
- ✅ Duplicate prevention
- ✅ Output formatting

---

## 🔧 Troubleshooting

### "Configuration errors: REDDIT_CLIENT_ID is not set"
→ Run `./setup.sh` to configure your credentials

### "No posts found"
→ Try adding more subreddits in your `.env` file  
→ Adjust search keywords in `config/config.py`

### Need help?
- Check `logs/flat_search.log` for detailed errors
- See full docs in [README.md](README.md)
- Review [API_KEYS_GUIDE.md](API_KEYS_GUIDE.md)

---

## 🎉 You're All Set!

Once configured, the bot will:
- ✅ Search Reddit every hour
- ✅ Find posts in your target neighborhoods
- ✅ Filter for housing keywords
- ✅ Prevent duplicates
- ✅ Save all results

**Phase 2** (Facebook scraping) can be added later - the architecture is ready!
