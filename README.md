# Utility-bot

A Discord bot with various utility commands.

## Features

- **Setup Command**: Helps users configure the bot for their server
- **Magic 8-Ball**: Get random predictions and answers to your questions
- **Basic Utility Commands**: Ping, echo, and more

## Installation

1. Clone this repository
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Copy `.env-example` to `.env` and add your Discord token:
   ```
   cp .env-example .env
   ```
4. Edit the `.env` file and add your Discord bot token

## Usage

Run the bot:
```
python main.py
```

### Commands

- `!setup` - Configure the bot for your server
- `!8ball <question>` - Ask the Magic 8-Ball a question
- `!ping` - Check bot latency
- `!echo <message>` - Repeat a message

## Requirements

- Python 3.8+
- discord.py 2.0+
- python-dotenv

## License

MIT