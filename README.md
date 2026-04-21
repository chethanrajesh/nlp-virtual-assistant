# 🤖 NLP Virtual Assistant

A beginner-friendly **rule-based chatbot** built with Python and NLTK. It understands natural language input, tokenizes it, and responds with helpful replies — and can even speak using text-to-speech!

## ✨ Features

- 🔤 **NLTK Tokenization** — breaks your input into meaningful tokens
- 🧠 **Rule-based Matching** — matches keywords to smart responses
- 🕐 **Live Date & Time** — tells you the current time and date dynamically
- 🔊 **Text-to-Speech** *(optional)* — speaks responses using `pyttsx3`
- 😄 **Fun Responses** — jokes, greetings, and more!

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/chethanrajesh/nlp-virtual-assistant.git
cd nlp-virtual-assistant
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

> **Note:** `pyttsx3` is optional. If not installed, the assistant still works — just without voice.

### 3. Run the chatbot
```bash
python chatbot.py
```

## 💬 Example Interactions

```
You: hello
  Assistant: Hello! How can I help you today?

You: what is the time
  Assistant: The current time is 10:00 AM.

You: tell me a joke
  Assistant: Why do programmers prefer dark mode? Because light attracts bugs!

You: bye
  Assistant: Goodbye! Have a great day!
```

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| NLTK | Tokenization |
| pyttsx3 | Text-to-speech *(optional)* |

## 📁 Project Structure

```
nlp-virtual-assistant/
├── chatbot.py        # Main chatbot script
├── requirements.txt  # Python dependencies
└── README.md         # Project documentation
```

## 📌 Try These Commands

| You say | Assistant replies |
|--------|------------------|
| `hello` / `hi` / `hey` | Greeting |
| `what is the time` | Current time |
| `what is the date` | Today's date |
| `tell me a joke` | A fun joke |
| `how are you` | Friendly reply |
| `bye` / `exit` | Ends the session |

## 👨‍💻 Author

**evola** — [@chethanrajesh](https://github.com/chethanrajesh)

---
*Built as an NLP beginner project to explore rule-based conversational AI.*
