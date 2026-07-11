"""
FanFlame — The Passion Companion for World Cup Fans
Built for DEV Weekend Challenge: Passion Edition (July 2026)

A Streamlit app that uses Google's Gemini API (google-genai SDK) to:
1. Generate a personalized "Passion Pledge" hype speech for your team
2. Build an instant rivalry trivia quiz between two teams
3. Score the "Passion Level" of fan chat messages/comments

Run with: streamlit run app.py
"""

import streamlit as st
import json
import re
from google import genai
from google.genai import types

# ----------------------------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------------------------
st.set_page_config(
    page_title="FanFlame — Passion Companion",
    page_icon="🔥",
    layout="centered",
)

MODEL = "gemini-2.5-flash"

TEAMS = [
    "Brazil", "Argentina", "France", "Germany", "Spain", "England",
    "Portugal", "Netherlands", "Italy", "Croatia", "Morocco", "Japan",
    "South Korea", "USA", "Mexico", "India", "Nigeria", "Belgium",
    "Uruguay", "Senegal",
]

# ----------------------------------------------------------------------
# STYLING
# ----------------------------------------------------------------------
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #0b0e17 0%, #131a2b 100%);
        color: #f5f5f5;
    }
    .flame-title {
        font-size: 2.6rem;
        font-weight: 800;
        background: linear-gradient(90deg, #ff5f6d, #ffc371);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    .flame-sub {
        color: #9aa5b1;
        margin-top: 0;
        margin-bottom: 1.5rem;
    }
    div.stButton > button {
        background: linear-gradient(90deg, #ff5f6d, #ffc371);
        color: #16181d;
        font-weight: 700;
        border: none;
        border-radius: 8px;
        padding: 0.6rem 1.2rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<p class="flame-title">🔥 FanFlame</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="flame-sub">The AI passion companion for World Cup fans — '
    "built with Gemini for DEV's Weekend Challenge: Passion Edition</p>",
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------
# GEMINI CLIENT
# ----------------------------------------------------------------------
with st.sidebar:
    st.header("⚙️ Setup")
    api_key = st.text_input(
        "Gemini API key",
        type="password",
        help="Get a free key at https://aistudio.google.com/app/apikey",
    )
    st.caption(
        "Your key stays in this browser session only — it is never stored "
        "or sent anywhere except Google's API."
    )
    st.divider()
    st.markdown(
        "**Built with:**\n"
        "- Streamlit\n"
        "- Gemini API (`google-genai`)\n\n"
        "**Prize category:** Best Use of Google AI 🤖"
    )


def get_client():
    if not api_key:
        st.warning("👈 Add your Gemini API key in the sidebar to continue.")
        st.stop()
    return genai.Client(api_key=api_key)


def call_gemini(prompt: str, temperature: float = 0.9) -> str:
    client = get_client()
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=temperature),
    )
    return response.text.strip()


def call_gemini_json(prompt: str):
    """Ask Gemini for strict JSON and parse it."""
    client = get_client()
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.8,
            response_mime_type="application/json",
        ),
    )
    text = response.text.strip()
    text = re.sub(r"^```json|```$", "", text).strip()
    return json.loads(text)


# ----------------------------------------------------------------------
# TABS
# ----------------------------------------------------------------------
tab1, tab2, tab3 = st.tabs(
    ["🎤 Passion Pledge", "🏆 Rivalry Trivia", "📊 Passion Meter"]
)

# ------------------------- TAB 1: PASSION PLEDGE -----------------------
with tab1:
    st.subheader("Generate your Passion Pledge")
    st.write(
        "Pick your team and get a one-of-a-kind hype speech written in "
        "your voice as a devoted fan — perfect to post before the big match."
    )

    col1, col2 = st.columns(2)
    with col1:
        team = st.selectbox("Your team", TEAMS, index=0, key="pledge_team")
    with col2:
        tone = st.selectbox(
            "Tone",
            ["Fiery & defiant", "Emotional & heartfelt", "Funny & chaotic", "Poetic"],
            key="pledge_tone",
        )

    fan_story = st.text_area(
        "Optional: a memory or reason you love this team",
        placeholder="e.g. I've watched every match with my dad since I was 7...",
        height=80,
    )

    if st.button("Generate my Passion Pledge 🔥", key="gen_pledge"):
        with st.spinner("Gemini is channeling your inner ultras..."):
            prompt = f"""
You are a passionate sports writer. Write a short (120-180 word) hype speech
called a "Passion Pledge" for a devoted fan of {team} ahead of a World Cup
match. Tone: {tone}.
{f"Weave in this personal memory naturally: {fan_story}" if fan_story else ""}
Make it feel personal, emotional, and quotable. Do not use hashtags.
End with one punchy one-line rallying cry on its own line.
"""
            pledge = call_gemini(prompt)
        st.success("Your Passion Pledge is ready!")
        st.markdown(f"> {pledge}")
        st.caption("Copy this into your submission post, socials, or group chat.")

# ------------------------- TAB 2: RIVALRY TRIVIA ------------------------
with tab2:
    st.subheader("Instant Rivalry Trivia")
    st.write(
        "Pick two rival teams and Gemini generates a 5-question trivia quiz "
        "about their history, legendary matches, and iconic players."
    )

    col1, col2 = st.columns(2)
    with col1:
        team_a = st.selectbox("Team A", TEAMS, index=0, key="riv_a")
    with col2:
        team_b = st.selectbox("Team B", TEAMS, index=1, key="riv_b")

    if st.button("Build the quiz 🏆", key="gen_trivia"):
        if team_a == team_b:
            st.error("Pick two different teams for a real rivalry!")
        else:
            with st.spinner("Digging through football history..."):
                prompt = f"""
Create a 5-question multiple-choice trivia quiz about the football rivalry
between {team_a} and {team_b}, covering historic matches, legendary players,
and World Cup moments. Return ONLY valid JSON in this exact shape, no
markdown fences, no commentary:

{{
  "questions": [
    {{
      "question": "...",
      "options": ["A", "B", "C", "D"],
      "correct_index": 0,
      "fun_fact": "one sentence fun fact explaining the answer"
    }}
  ]
}}
"""
                quiz = call_gemini_json(prompt)
            st.session_state["quiz"] = quiz
            st.session_state["quiz_answers"] = {}

    if "quiz" in st.session_state:
        quiz = st.session_state["quiz"]
        st.divider()
        for i, q in enumerate(quiz.get("questions", [])):
            st.markdown(f"**{i + 1}. {q['question']}**")
            choice = st.radio(
                "Choose one",
                q["options"],
                key=f"q_{i}",
                label_visibility="collapsed",
            )
            st.session_state["quiz_answers"][i] = q["options"].index(choice)

        if st.button("Check my score ✅"):
            score = 0
            for i, q in enumerate(quiz.get("questions", [])):
                user_choice = st.session_state["quiz_answers"].get(i)
                correct = q["correct_index"]
                if user_choice == correct:
                    score += 1
                    st.success(f"Q{i + 1}: Correct! {q['fun_fact']}")
                else:
                    st.error(
                        f"Q{i + 1}: Not quite — correct answer was "
                        f"'{q['options'][correct]}'. {q['fun_fact']}"
                    )
            st.markdown(f"### Final score: {score}/{len(quiz.get('questions', []))}")

# ------------------------- TAB 3: PASSION METER --------------------------
with tab3:
    st.subheader("Passion Meter")
    st.write(
        "Paste a fan chat message, comment, or tweet and Gemini scores how "
        "much raw football passion is packed into it — with a breakdown."
    )

    message = st.text_area(
        "Fan message",
        placeholder="e.g. WE HAVE WAITED 36 YEARS FOR THIS, I CANNOT BREATHE 😭⚽🔥",
        height=100,
    )

    if st.button("Measure the passion 📊", key="gen_meter"):
        if not message.strip():
            st.error("Paste a message first!")
        else:
            with st.spinner("Reading between the exclamation marks..."):
                prompt = f"""
Analyze the football/sports passion level of this fan message on a scale of
0-100, where 0 is completely neutral and 100 is maximum devoted-fan energy.
Message: "{message}"

Return ONLY valid JSON, no markdown fences:
{{
  "passion_score": <int 0-100>,
  "mood": "<one or two word mood label>",
  "explanation": "<one sentence explaining the score>",
  "fan_archetype": "<a fun archetype name for this kind of fan>"
}}
"""
                result = call_gemini_json(prompt)
            score = result["passion_score"]
            st.metric("Passion Score", f"{score}/100", result.get("mood", ""))
            st.progress(score / 100)
            st.write(f"**Archetype:** {result.get('fan_archetype', '')}")
            st.caption(result.get("explanation", ""))

st.divider()
st.caption(
    "Made with 🔥 for the DEV Weekend Challenge: Passion Edition · "
    "Powered by Gemini API"
)