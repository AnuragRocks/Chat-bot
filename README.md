# AI Chatbot

A simple command-line chatbot powered by Groq's Llama 3.3 70B model.

## Features
- Real-time conversational AI
- Fast responses using Groq API
- Simple command-line interface
- Error handling and graceful exit

## Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd chatbot
```

### 2. Create a virtual environment
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
# source .venv/bin/activate  # On Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up your API key
1. Get a free API key from [Groq Console](https://console.groq.com/keys)
2. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env  # On Windows
   # cp .env.example .env  # On Mac/Linux
   ```
3. Open `.env` and replace `your_groq_api_key_here` with your actual API key

### 5. Load environment variables
```bash
# On Windows PowerShell:
Get-Content .env | ForEach-Object { if ($_ -match '^([^=]+)=(.*)$') { [Environment]::SetEnvironmentVariable($matches[1], $matches[2], 'Process') } }

# On Mac/Linux:
# export $(cat .env | xargs)
```

### 6. Run the chatbot
```bash
python main.py
```

## Usage
- Type your message and press Enter to chat
- Type `quit`, `exit`, or `bye` to stop the chatbot
- Press `Ctrl+C` to force quit

## Why Groq?
- **Free** to use with generous limits
- **Fast** response times
- **Powerful** Llama 3.3 70B model
- No credit card required for API access

## Project Structure
```
chatbot/
├── main.py              # Main chatbot application
├── requirements.txt     # Python dependencies
├── .env                 # Your API key (not tracked by git)
├── .env.example         # Template for environment variables
├── .gitignore          # Files to exclude from git
└── README.md           # This file
```

## License
MIT
