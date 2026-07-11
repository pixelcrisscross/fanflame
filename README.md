# 🔥 FanFlame — The Passion Companion for World Cup Fans

Built for the [DEV Weekend Challenge: Passion Edition](https://dev.to/challenges/weekend-2026-07-09) (July 2026).

FanFlame is a Streamlit app powered by the **Gemini API** that helps World Cup
fans express and explore their passion for the game in three ways:

1. **🎤 Passion Pledge** — generates a personalized hype speech for your team,
   in your chosen tone, optionally woven with a personal memory.
2. **🏆 Rivalry Trivia** — instantly builds a 5-question multiple-choice quiz
   about any two rival teams' football history.
3. **📊 Passion Meter** — scores how much devoted-fan energy is packed into a
   fan chat message, tweet, or comment, with a fun "fan archetype" label.

## Why this fits the theme

The World Cup is the purest expression of football passion — rivalries,
devotion, heartbreak, and joy all at once. FanFlame turns that passion into
something interactive: fans can *generate* their own hype, *test* their
rivalry knowledge, and *measure* the intensity of their own fandom.

## Tech stack

- **Google AI (Gemini API)** via the official `google-genai` Python SDK —
  qualifies for the **Best Use of Google AI** prize category.
- **Streamlit** for the UI.

## Setup — copy and paste

```bash
# 1. Clone / unzip this folder, then cd into it
cd fanflame

# 2. Create a virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Get a free Gemini API key
# -> https://aistudio.google.com/app/apikey

# 5. Run the app
streamlit run app.py
```

The app will open at `http://localhost:8501`. Paste your Gemini API key into
the sidebar field — it's only used client-side for that session and never
stored or logged.

## Project structure

```
fanflame/
├── app.py             # Streamlit app (all three features)
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

## Notes for judges / reviewers

- All Gemini calls happen through `google-genai`'s `client.models.generate_content`,
  using structured JSON output (`response_mime_type="application/json"`) for
  the trivia and passion-meter features so responses render reliably in the UI.
- No API key is hardcoded anywhere in the repo — it's entered at runtime in
  the sidebar and held only in the Streamlit session.
- This project and its repository were started and completed entirely within
  the July 10–13, 2026 challenge window.

## Submission

- **Prize category:** Best Use of Google AI
- **Theme fit:** Passion / World Cup fandom
- **Tag used on DEV:** `#weekendchallenge`