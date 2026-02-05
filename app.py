import streamlit as st
import os
from file_loader import load_text
from text_utils import detect_language, preprocess_text
from tts_engine import synthesize, VOICE_MAP

st.set_page_config(page_title="TTS using Neural Voices", layout="centered")

st.title("🗣️ TTS using Neural Voices (Offline)")
st.caption("English | No API • Neural Voices")

text = st.text_area("Paste text here", height=200)

uploaded = st.file_uploader(
    "Or upload a text file",
    type=["txt", "md", "doc", "docx", "pdf"]
)

if uploaded:
    try:
        text = load_text(uploaded)
        st.success(f"Loaded {uploaded.name}")
    except Exception as e:
        st.error(f"Failed to read file: {e}")
        
if text:
    lang = detect_language(text)
    st.success(f"Detected language: {lang.upper()}")

    voices = VOICE_MAP[lang]
    voice_idx = st.selectbox(
        "Select Voice",
        list(range(len(voices))),
        format_func=lambda i: os.path.basename(voices[i])
    )

    speed = st.slider(
        "Speech Speed",
        min_value=0.5,
        max_value=2.0,
        value=1.0,
        step=0.25
    )

    if lang == "sa":
        st.info("🕉 Sanskrit chanting mode enabled")
        if speed > 1.25:
            speed = 1.25

    if st.button("▶ Generate Speech"):
        os.makedirs("output", exist_ok=True)
        out_file = os.path.join("output", "output.wav")

        processed_text = preprocess_text(text, lang)

        try:
            synthesize(
                processed_text,
                lang,
                voice_idx,
                speed,
                out_file
            )
        except Exception as e:
            st.error(f"TTS failed: {e}")
        else:
            if os.path.exists(out_file) and os.path.getsize(out_file) > 0:
                st.audio(out_file)
                st.download_button(
                    "⬇ Download Audio",
                    data=open(out_file, "rb"),
                    file_name="tts_output.wav"
                )
            else:
                st.error("Audio file was not generated.")
st.caption(f"📄 Characters loaded: {len(text)}")
