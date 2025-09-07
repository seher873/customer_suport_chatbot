
# config/settings.py
import os

# Gemini API key environment variable se le rahe hain
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Agar key set na ho to warning
if not GEMINI_API_KEY:
    raise ValueError("⚠️ Gemini API key missing! Please set GEMINI_API_KEY in your environment.")

# Default Gemini model
GEMINI_MODEL = "gemini-1.5-flash"

# Yaha future me aur settings add kar sakte ho, jaise temperature, top_p, logging, etc.
MODEL_SETTINGS = {
    "temperature": 0.7,
    "top_p": 0.9,
}
