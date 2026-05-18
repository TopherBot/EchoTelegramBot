# EchoTelegramBot

A tiny Python Telegram bot that echoes back any text message it receives. Perfect for rapid scaffolding and quick testing of Telegram interactions.

## Setup

1. **Install dependencies**
   ```bash
   pip install python-telegram-bot==20.0
   ```
2. **Create a bot** via @BotFather and obtain its token.
3. **Export the token** as an environment variable:
   ```bash
   export TELEGRAM_TOKEN=YOUR_BOT_TOKEN
   ```
4. **Run the bot**
   ```bash
   python bot.py
   ```

The bot will start polling and echo every text message it receives.

## License
MIT
