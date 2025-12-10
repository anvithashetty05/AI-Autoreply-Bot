AI Auto-Reply Bot – Naruto 🤖💬

A fully automated chat-reply bot that reads chat history, detects the latest message, and generates a humorous, context-aware response using OpenAI GPT-3.5-Turbo.
Naruto interacts with your chat application like a real user — selecting messages, analyzing them, generating replies, and sending them automatically.

🚀 Features
🔁 Automated Chat Interaction

Uses PyAutoGUI to control mouse & keyboard actions.

Automatically selects, copies, and pastes chat messages.

Sends replies without any manual interaction.

🧠 Chat History Analysis

Reads chat messages directly from the screen via clipboard.

Detects whether a target user sent the latest message.

Analyzes message context before responding.

😂 Humorous AI-Generated Replies

Uses OpenAI GPT-3.5-Turbo to create funny, roast-style responses.

Custom persona — Naruto, a witty and expressive character.

Easily customizable to any tone or personality.

📋 Clipboard Integration

Uses pyperclip to manage copied chat text.

Automatically pastes AI-generated responses into the chat app.

🛠️ Tech Stack
Library / Tool	Purpose
PyAutoGUI	Mouse & keyboard automation
pyperclip	Clipboard copy/paste
time	Delay & timing control
OpenAI API	Generate AI responses
📂 Project Structure
AI-Autoreply-Bot/
│── main.py            # Main automation script
│── openai.py          # OpenAI integration logic
│── config.py          # API keys / settings
│── README.md
└── requirements.txt

