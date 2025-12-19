#!/bin/bash

# Quick Setup Script for Bangalore Flat Search Bot
# This script helps you set up the necessary configuration

echo "🏠 Bangalore Flat Search Bot - Quick Setup"
echo "=========================================="
echo ""

# Check if .env exists
if [ -f ".env" ]; then
    echo "✅ .env file already exists"
    echo ""
    read -p "Do you want to reconfigure? (y/n): " reconfigure
    if [ "$reconfigure" != "y" ]; then
        echo "Keeping existing configuration."
        exit 0
    fi
fi

echo "📝 Creating .env file from template..."
cp .env.example .env

echo ""
echo "🔑 Reddit API Setup Required"
echo "=========================================="
echo ""
echo "Follow these steps to get your Reddit API credentials:"
echo ""
echo "1. Go to: https://www.reddit.com/prefs/apps"
echo "2. Click 'create app' or 'create another app'"
echo "3. Fill in:"
echo "   - Name: bangalore-flat-finder"
echo "   - Type: script"
echo "   - Redirect URI: http://localhost:8080"
echo "4. Click 'create app'"
echo ""
echo "You will see:"
echo "  - Client ID: (14 characters under your app name)"
echo "  - Client Secret: (next to 'secret')"
echo ""

read -p "Press Enter when you have your credentials ready..."

echo ""
echo "Enter your Reddit API credentials:"
echo ""

read -p "Reddit Client ID: " client_id
read -p "Reddit Client Secret: " client_secret
read -p "Subreddits to monitor (comma-separated, e.g., bangalore,BangaloreHousing): " subreddits

# Update .env file
sed -i '' "s/REDDIT_CLIENT_ID=.*/REDDIT_CLIENT_ID=$client_id/" .env
sed -i '' "s/REDDIT_CLIENT_SECRET=.*/REDDIT_CLIENT_SECRET=$client_secret/" .env
sed -i '' "s/REDDIT_SUBREDDITS=.*/REDDIT_SUBREDDITS=$subreddits/" .env

echo ""
echo "✅ Configuration saved to .env"
echo ""
echo "🧪 Testing configuration..."
python3 -c "from config.config import validate_config; validate_config(); print('✅ Configuration is valid!')"

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 Setup complete!"
    echo ""
    echo "Next steps:"
    echo "  1. Run a test search: python3 main.py --once"
    echo "  2. Start continuous monitoring: python3 main.py"
    echo ""
else
    echo ""
    echo "⚠️  Configuration validation failed. Please check your credentials."
    echo "You can manually edit the .env file to fix any issues."
    echo ""
fi
