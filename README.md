# Screenshot to Telegram

This script captures a screenshot of a specific element from the Nifty Indices website and sends it to Telegram using Selenium and the Telegram Bot API.

## Prerequisites

1. **Python 3.7+** installed on your system
2. **Chrome browser** installed
3. **ChromeDriver** - Download from [ChromeDriver Downloads](https://chromedriver.chromium.org/downloads) or install via package manager
4. **Telegram Bot Token** - Create a bot using [@BotFather](https://t.me/BotFather) on Telegram
5. **Telegram Chat ID** - Get your chat ID by messaging [@userinfobot](https://t.me/userinfobot) on Telegram

## Installation

1. Install required Python packages:
```bash
pip install -r requirements.txt
```

2. Install ChromeDriver:
   - **Windows**: Download from ChromeDriver website and add to PATH, or use:
     ```bash
     pip install webdriver-manager
     ```
   - **Linux/Mac**: 
     ```bash
     # Ubuntu/Debian
     sudo apt-get install chromium-chromedriver
     
     # Mac (using Homebrew)
     brew install chromedriver
     ```

## Configuration

### Option 1: Environment Variables (Recommended)

Set environment variables before running:

**Windows (PowerShell):**
```powershell
$env:TELEGRAM_BOT_TOKEN="your_bot_token_here"
$env:TELEGRAM_CHAT_ID="your_chat_id_here"
```

**Windows (CMD):**
```cmd
set TELEGRAM_BOT_TOKEN=your_bot_token_here
set TELEGRAM_CHAT_ID=your_chat_id_here
```

**Linux/Mac:**
```bash
export TELEGRAM_BOT_TOKEN="your_bot_token_here"
export TELEGRAM_CHAT_ID="your_chat_id_here"
```

### Option 2: Edit the Script

Edit `screenshot_to_telegram.py` and replace:
- `TELEGRAM_BOT_TOKEN = 'YOUR_BOT_TOKEN_HERE'`
- `TELEGRAM_CHAT_ID = 'YOUR_CHAT_ID_HERE'`

## How to Get Telegram Credentials

### 1. Create a Telegram Bot

1. Open Telegram and search for [@BotFather](https://t.me/BotFather)
2. Send `/newbot` command
3. Follow the instructions to name your bot
4. Copy the bot token provided (looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

### 2. Get Your Chat ID

1. Open Telegram and search for [@userinfobot](https://t.me/userinfobot)
2. Start a conversation with the bot
3. It will reply with your chat ID (a number like: `123456789`)

## Usage

Run the script:

```bash
python screenshot_to_telegram.py
```

The script will:
1. Open Chrome browser
2. Navigate to the Nifty Indices website
3. Wait for the specified element to load
4. Capture a screenshot of that element
5. Send the screenshot to your Telegram chat

## Customization

You can modify the script to:
- Change the URL or XPath
- Run in headless mode (set `headless=True` in the `run()` method)
- Change the caption for the Telegram message
- Adjust wait times for page loading

## Troubleshooting

### ChromeDriver Issues

If you get ChromeDriver errors:
- Make sure ChromeDriver version matches your Chrome browser version
- Add ChromeDriver to your system PATH
- Or use `webdriver-manager` package to auto-manage drivers

### Element Not Found

If the element is not found:
- The website structure may have changed
- Try inspecting the page to get the updated XPath
- Increase the `wait_time` parameter

### Telegram Sending Failed

- Verify your bot token is correct
- Make sure you've started a conversation with your bot
- Verify your chat ID is correct
- Check your internet connection

## License

This script is provided as-is for educational and personal use.

