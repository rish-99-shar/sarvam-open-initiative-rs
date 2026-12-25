"""Day 1 starter: explain a confusing sentence in Hindi, then read it aloud.

Setup:
    pip install sarvamai
    export SARVAM_API_KEY="your key"   (never write the key in this file)
    python starter.py
"""

import os

from sarvamai import SarvamAI
from sarvamai.play import save

client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

text = "Your application is on hold because the name on your two documents does not match."

# 1. Translate into Hindi
result = client.text.translate(
    input=text,
    source_language_code="en-IN",
    target_language_code="hi-IN",
)
print(result.translated_text)

# 2. Speak the Hindi version
audio = client.text_to_speech.convert(
    text=result.translated_text,
    language_code="hi-IN",
    model="bulbul:v4-flash",
    speaker="simran_en_customer",
)
save(audio, "output.wav")
print("Saved output.wav")
