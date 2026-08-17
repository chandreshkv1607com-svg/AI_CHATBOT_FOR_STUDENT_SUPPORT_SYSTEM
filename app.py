import os

import streamlit as st
from dotenv import load_dotenv

from chatbot import get_response, setup_gemini

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
load_dotenv(os.path.join(BASE_DIR, ".env"))

st.set_page_config(page_title="Campus Compass", page_icon="🎓", layout="wide", initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
    .stApp {background:#f6f7fb;color:#172033} #MainMenu,footer,header{visibility:hidden}
    .block-container{max-width:1080px;padding-top:2.1rem;padding-bottom:5rem}
    .hero{background:linear-gradient(120deg,#182b5b 0%,#315aaf 58%,#5a7de0 100%);border-radius:24px;padding:2.2rem 2.5rem;color:white;box-shadow:0 16px 34px rgba(35,71,151,.22);margin-bottom:1.5rem}
    .eyebrow{font-size:.78rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;opacity:.75}.hero h1{font-size:2.35rem;margin:.35rem 0 .5rem;line-height:1.1}.hero p{font-size:1rem;margin:0;opacity:.88;max-width:630px}
    .section-title,.chat-label{font-size:1.05rem;font-weight:750;color:#1d2940;margin:.25rem 0 .8rem}
    .topic-card{background:white;border:1px solid #e5e8f0;border-radius:15px;padding:1rem;min-height:105px;box-shadow:0 4px 12px rgba(22,35,62,.04)}.topic-card h3{font-size:.96rem;color:#1b2950;margin:0 0 .32rem}.topic-card p{font-size:.82rem;color:#687386;margin:0;line-height:1.4}
    .notice{background:#edf4ff;border-left:4px solid #4c7de6;border-radius:10px;padding:.75rem 1rem;color:#34486e;font-size:.88rem;margin:1.5rem 0 .5rem}.chat-label{margin:1.5rem 0 .1rem}.chat-help{color:#758096;font-size:.88rem;margin-bottom:.75rem}
    .stChatMessage{background:white;border:1px solid #e6e9f0;border-radius:16px;padding:.45rem .8rem;margin-bottom:.7rem;color:#172033 !important}
    .stChatMessage *, .stChatMessage p, .stChatMessage li, .stChatMessage span, .stChatMessage div {color:#172033 !important}
    .stChatMessage code {color:#172033 !important;background:#eef2fa !important}
    div[data-testid="stChatInput"] {background:#ffffff !important;border:1px solid #cfd7e6 !important;border-radius:14px !important}
    div[data-testid="stChatInput"] textarea, div[data-testid="stChatInput"] textarea:focus {color:#172033 !important;background:#ffffff !important;caret-color:#172033 !important}
    div[data-testid="stChatInput"] textarea::placeholder {color:#667085 !important;opacity:1 !important}
    div[data-testid="stChatInput"] button {background:#315aaf !important;color:#ffffff !important}
    div[data-testid="stBottom"], div[data-testid="stBottom"] > div, div[data-testid="stBottomBlockContainer"] {background:#f6f7fb !important}
    div[data-testid="stBottom"] {border-top:1px solid #e2e7f0 !important}
    div[data-testid="stButton"] button{border-radius:10px;border-color:#d9dfeb;color:#30466f;background:white;font-size:.83rem}div[data-testid="stButton"] button:hover{border-color:#5d83dc;color:#244caa}
    </style>
    """,
    unsafe_allow_html=True,
)

if "messages" not in st.session_state:
    st.session_state.messages = []

st.markdown("""<div class="hero"><div class="eyebrow">Student support centre</div><h1>Campus Compass</h1><p>Your friendly guide for campus questions. Get quick, clear help with the things students need most.</p></div>""", unsafe_allow_html=True)

title_column, clear_column = st.columns([4, 1])
with title_column:
    st.markdown('<div class="section-title">What can we help with today?</div>', unsafe_allow_html=True)
with clear_column:
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

cards = [("📝", "Admissions", "Eligibility, application steps, and documents"), ("💳", "Fees & payments", "Fee details, due dates, and payment support"), ("📚", "Campus services", "Library, hostel, and student facilities"), ("💼", "Career support", "Placements, internships, and scholarships")]
for column, (icon, title, description) in zip(st.columns(4), cards):
    with column:
        st.markdown(f'<div class="topic-card"><h3>{icon} {title}</h3><p>{description}</p></div>', unsafe_allow_html=True)

st.markdown('<div class="notice">💡 <strong>Quick tip:</strong> Choose a prompt below or type your question in your own words.</div>', unsafe_allow_html=True)

quick_questions = ["What documents are required for admission?", "How can I pay my college fees?", "What are the library working hours?", "Tell me about placement support."]
selected_question = None
for column, prompt in zip(st.columns(4), quick_questions):
    with column:
        if st.button(prompt, key=prompt, use_container_width=True):
            selected_question = prompt

st.markdown('<div class="chat-label">Ask Campus Compass</div><div class="chat-help">Your conversation stays here until you clear it.</div>', unsafe_allow_html=True)
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar="🎓" if message["role"] == "assistant" else "🙂"):
        st.markdown(message["content"])

question = selected_question or st.chat_input("Type a question about student services…")
api_key = os.getenv("GEMINI_API_KEY")
if question:
    with st.chat_message("user", avatar="🙂"):
        st.markdown(question)
    st.session_state.messages.append({"role": "user", "content": question})
    if not api_key:
        st.error("Gemini API key not found. Add GEMINI_API_KEY to your .env file.")
    else:
        try:
            with st.spinner("Campus Compass is preparing an answer…"):
                answer = get_response(setup_gemini(api_key), question)
            with st.chat_message("assistant", avatar="🎓"):
                st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
        except Exception as error:
            error_message = str(error)
            if "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
                st.warning("The daily Gemini request limit has been reached. Please try again after the quota resets.")
            elif "503" in error_message:
                st.warning("Gemini is temporarily busy. Please try again in a few minutes.")
            else:
                st.error(f"We could not get an answer right now.\n\n{error_message}")
