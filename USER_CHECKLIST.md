# 📋 User Action Checklist - Start Here!

## What You Need to Provide

### ✅ For Reddit (Required)

1. **Reddit API Credentials**
   - [ ] Reddit Client ID (from https://www.reddit.com/prefs/apps)
   - [ ] Reddit Client Secret (from https://www.reddit.com/prefs/apps)
   
   **How to get these**: See [API_KEYS_GUIDE.md](API_KEYS_GUIDE.md)

2. **Subreddits to Monitor**
   - [ ] List of subreddit names (e.g., `bangalore,BangaloreHousing,r4rindia`)
   
   **Suggestions**:
   - `bangalore` - Main Bangalore subreddit
   - `BangaloreHousing` - If it exists
   - `r4rindia` - Roommate finding
   - `IndianHousing` - India-wide housing

---

### ✅ For Facebook (Optional - Phase 2)

3. **Facebook Account** (preferably NOT your main account!)
   - [ ] Facebook email address
   - [ ] Facebook password
   
   **⚠️ Security**: Use a dedicated account, not your personal Facebook!

4. **Facebook Groups to Monitor**
   - [ ] List of Facebook group URLs
   
   **How to find**:
   1. Search "Bangalore Flat" on Facebook
   2. Join relevant groups
   3. Copy the group URL (e.g., `https://www.facebook.com/groups/123456`)
   
   **Example groups to search for**:
   - "Bangalore Flat and Flatmates"
   - "Bangalore PG Accommodation"
   - "Bangalore Roommates"
   - "Flat Rent in Bangalore"

---

## Quick Setup Steps

### Step 1: Get Reddit Credentials (5 minutes)

```
1. Go to: https://www.reddit.com/prefs/apps
2. Click "create app"
3. Fill in:
   - Name: bangalore-flat-finder
   - Type: script
   - Redirect URI: http://localhost:8080
4. Copy Client ID and Client Secret
```

### Step 2: Choose Subreddits

Decide which subreddits you want to monitor. Start with 2-3:

```
Example: bangalore,BangaloreHousing,r4rindia
```

### Step 3: Run Setup Script

```bash
cd /Users/mayankmittal/Documents/script_files/flat_search
./setup.sh
```

The script will ask for:
- ✅ Reddit Client ID
- ✅ Reddit Client Secret  
- ✅ Subreddits list

### Step 4: Test Reddit (Immediately!)

```bash
python3 main.py --once
```

If this works, Reddit is ready! ✅

---

## For Facebook (Do This AFTER Reddit Works)

### Step 5: Get Facebook Credentials

- [ ] Create a dedicated Facebook account (or use existing)
- [ ] Find 2-3 Bangalore housing groups
- [ ] Join those groups
- [ ] Copy the group URLs

### Step 6: Add to .env File

Edit `.env` file and add:

```bash
FACEBOOK_EMAIL=your_facebook_email@example.com
FACEBOOK_PASSWORD=your_facebook_password
FACEBOOK_GROUPS=https://www.facebook.com/groups/123456,https://www.facebook.com/groups/789012
```

### Step 7: Test Facebook

```bash
python3 main.py --once --facebook
```

Watch for the Chrome browser to open and login.

---

## Summary - What I Need From You

### Right Now (To Test Reddit):
1. ✅ **Reddit Client ID** - Get from reddit.com/prefs/apps
2. ✅ **Reddit Client Secret** - Get from reddit.com/prefs/apps
3. ✅ **Subreddit names** - Which subreddits to monitor?

### Later (To Test Facebook):
4. ⏰ **Facebook email** - For login
5. ⏰ **Facebook password** - For login
6. ⏰ **Facebook group URLs** - Which groups to search?

---

## Next Steps

**Immediate**:
1. Get Reddit credentials (5 min)
2. Decide on 2-3 subreddits
3. Run `./setup.sh`
4. Test with `python3 main.py --once`

**After Reddit Works**:
1. Find Facebook groups
2. Add Facebook credentials to `.env`
3. Test with `python3 main.py --once --facebook`

---

## Need Help?

- **Reddit API**: See [API_KEYS_GUIDE.md](API_KEYS_GUIDE.md)
- **Facebook Setup**: See [FACEBOOK_SETUP.md](FACEBOOK_SETUP.md)
- **Quick Start**: See [QUICKSTART.md](QUICKSTART.md)
- **Full Docs**: See [README.md](README.md)

---

## Recommended Approach

**Start Simple → Add Complexity**:

1. ✅ **Start**: Reddit only (stable, fast, reliable)
2. ✅ **Test**: Run for a few hours, verify it works
3. ✅ **Expand**: Add Facebook if you need more coverage

**Don't try to set up everything at once!** Get Reddit working first.
