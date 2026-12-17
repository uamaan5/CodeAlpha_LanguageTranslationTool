import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
from io import BytesIO

st.set_page_config(page_title="LinguaFlow | Translator", page_icon="🌍", layout="centered")

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg,#eef2ff 0%,#f8fafc 55%,#ecfeff 100%);}
.block-container {max-width: 900px; padding-top: 2.5rem;}
.hero {padding: 1.5rem 1.8rem; border-radius: 22px; background: linear-gradient(120deg,#312e81,#2563eb); color:white; margin-bottom:1.2rem;}
.hero h1 {font-size:2.2rem; margin:0;} .hero p {opacity:.9; margin:.35rem 0 0;}
.result {background:white; border:1px solid #dbeafe; border-radius:16px; padding:1rem 1.2rem; min-height:100px;}
</style>
<div class="hero"><h1>🌍 LinguaFlow</h1><p>Translate naturally across languages — fast, simple and accessible.</p></div>
""", unsafe_allow_html=True)

LANGUAGES = {
    "Auto Detect": "auto", "English": "en", "Hindi": "hi", "Urdu": "ur",
    "Spanish": "es", "French": "fr", "German": "de", "Arabic": "ar",
    "Chinese (Simplified)": "zh-CN", "Japanese": "ja", "Korean": "ko",
    "Portuguese": "pt", "Russian": "ru", "Bengali": "bn", "Tamil": "ta",
    "Telugu": "te", "Marathi": "mr", "Gujarati": "gu", "Punjabi": "pa"
}

left, right = st.columns(2)
with left:
    source_name = st.selectbox("From", list(LANGUAGES), index=0)
with right:
    target_name = st.selectbox("To", [x for x in LANGUAGES if x != "Auto Detect"], index=1)

source = LANGUAGES[source_name]
target = LANGUAGES[target_name]
text = st.text_area("Your text", placeholder="Type or paste something to translate…", height=170, max_chars=5000)
st.caption(f"{len(text)} / 5000 characters")

if st.button("✨ Translate", type="primary", use_container_width=True):
    if not text.strip():
        st.warning("Please enter some text first.")
    elif source == target:
        st.info("Source and target languages are the same.")
    else:
        try:
            with st.spinner("Translating…"):
                translated = GoogleTranslator(source=source, target=target).translate(text.strip())
            st.session_state["translated"] = translated
            st.session_state["target_name"] = target_name
        except Exception as exc:
            st.error(f"Translation failed. Check your internet connection and try again. Details: {exc}")

if st.session_state.get("translated"):
    st.subheader("Translation")
    st.markdown(f'<div class="result">{st.session_state["translated"]}</div>', unsafe_allow_html=True)
    a, b = st.columns(2)
    with a:
        st.download_button("⬇️ Download translation", st.session_state["translated"], file_name="translation.txt", use_container_width=True)
    with b:
        if st.button("🔊 Listen", use_container_width=True):
            try:
                audio = BytesIO()
                code = LANGUAGES[st.session_state["target_name"]]
                tts_code = "zh-CN" if code == "zh-CN" else code
                gTTS(st.session_state["translated"], lang=tts_code).write_to_fp(audio)
                st.audio(audio.getvalue(), format="audio/mp3")
            except Exception as exc:
                st.warning(f"Text-to-speech is unavailable for this language: {exc}")

st.divider()
st.caption("Built for the CodeAlpha Artificial Intelligence Internship · Translation powered by GoogleTranslator (deep-translator).")
