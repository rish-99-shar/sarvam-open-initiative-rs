# Sarvam Open Initiative

A solo project by Rishabh Sharma for the Sarvam Year-End Hackathon 2026 (Open Initiative track).

**Goal:** solve a real Indian pain point using Sarvam's voice and language AI.

**Status:** Day 1. Researching the problem and setting up the first Sarvam API calls.

## What works so far

`starter.py` is a small first step. It takes one confusing English sentence, then:

1. Translates it into Hindi with Sarvam's text translation API
2. Reads the Hindi aloud with Bulbul and saves it as `output.wav`

## Setup

You need Python 3 and a Sarvam API key.

```bash
pip install -r requirements.txt
export SARVAM_API_KEY="your key"
python starter.py
```

Keep your key in the environment variable. Never commit it to this repo.
