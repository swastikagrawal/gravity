# Gravity
A Python-based voice assistant that controls your desktop using speech.

---

## Features
- Voice controlled using your microphone
- Wikipedia search
- Fetch latest news by category
- Tell time and date
- Open apps like Chrome, VS Code, Calculator, Powershell
- Open websites like Google, YouTube, WhatsApp, Gmail
- Play music from your local library
- Take screenshots
- Control system volume
- Coin toss
- Birthday wish on startup
- Reset functionality with password protection

---

## Tech Stack
- Python
- Google Speech Recognition
- Text to Speech

---

## How it Works
1. Program starts and wishes you based on time and gender
2. Listens for your voice command
3. Processes the command and performs the action
4. Keeps listening for the next command
5. Say "quit" or "go to sleep" to exit

---

## Setup
Install dependencies:
```bash
pip install -r requirements.txt
```
Replace the News API key in the code:
```bash
YOUR_NEWS_API_KEY = "your_news_api_key"  # get your key from newsapi.org
```
Run:
```bash
python main.py
```
