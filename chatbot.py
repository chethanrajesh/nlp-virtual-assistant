# ─────────────────────────────────────────
#   Virtual Assistant  |  NLP Beginner
# ─────────────────────────────────────────

import datetime
import threading
import nltk
nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)

# Optional: text-to-speech
try:
    import pyttsx3
    TTS = True
except ImportError:
    TTS = False

def _speak_thread(text):
    """Run pyttsx3 in its own thread — fixes the Windows blocking bug."""
    engine = pyttsx3.init()
    engine.setProperty("rate", 160)
    engine.say(text)
    engine.runAndWait()
    engine.stop()

# ── Preprocessing ────────────────────────
def preprocess(text):
    """Lowercase and tokenise the input."""
    text   = text.lower().strip()
    tokens = nltk.word_tokenize(text)   # split into individual words
    return text, tokens

# ── Text-to-Speech ───────────────────────
def speak(text):
    """Print the response and optionally speak it."""
    print(f"\n  Assistant: {text}\n")
    if TTS:
        # Each call gets a fresh thread so it never blocks the loop
        t = threading.Thread(target=_speak_thread, args=(text,), daemon=True)
        t.start()
        t.join()   # wait for speech to finish before next input

# ── Response Rules ───────────────────────
# Each entry: (keywords to match, response)
RULES = [
    (["hello", "hi", "hey"],
        "Hello! How can I help you today?"),

    (["how", "are", "you"],
        "I am doing great, thank you for asking!"),

    (["what", "your", "name"],
        "I am your NLP Virtual Assistant."),

    (["time"],
        lambda: f"The current time is {datetime.datetime.now().strftime('%I:%M %p')}."),

    (["date", "today"],
        lambda: f"Today is {datetime.datetime.now().strftime('%A, %d %B %Y')}."),

    (["day"],
        lambda: f"Today is {datetime.datetime.now().strftime('%A')}."),

    (["weather"],
        "I cannot check live weather yet, but it looks great outside!"),

    (["joke"],
        "Why do programmers prefer dark mode? Because light attracts bugs!"),

    (["thank", "thanks"],
        "You are welcome! Anything else I can help with?"),

    (["bye", "exit", "quit", "goodbye"],
        "__EXIT__"),
]

def get_response(tokens):
    """Match tokens against rules and return the right response."""
    token_set = set(tokens)

    for keywords, response in RULES:
        # Check if ANY keyword from the rule appears in the user input
        if any(kw in token_set for kw in keywords):
            # If the response is a function (lambda), call it for live data
            return response() if callable(response) else response

    return "Sorry, I did not understand that. Try: hello, time, date, joke, or bye."

# ── Program UI ───────────────────────────
print("=" * 45)
print("      VIRTUAL ASSISTANT  |  NLP Project")
print("=" * 45)
print(f"  NLP   : NLTK tokenization + rule-based")
print(f"  Voice : {'Enabled (pyttsx3)' if TTS else 'Disabled (pip install pyttsx3)'}")
print("=" * 45)
print("  Try : hello | time | date | joke | bye")
print("=" * 45)

while True:
    user_input = input("\nYou: ").strip()
    if not user_input:
        continue

    text, tokens = preprocess(user_input)
    response     = get_response(tokens)

    if response == "__EXIT__":
        speak("Goodbye! Have a great day!")
        break

    speak(response)
