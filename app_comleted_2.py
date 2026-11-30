import streamlit as st
import edge_tts
import asyncio
st.title("convert text to speech")
text = st.text_area("enter your text")
lang = st.selectbox("select your language",["عربي","English"])
VOICES = {
    "عربي": {
        
        " سلمى (امرأة - العراق)": "ar-IR-SalmaNeural",
        " يوسف (رجل - السعودية)":         "ar-SA-YousefNeural",
        " ايمن (رجل - الاردن)":       "ar-JO-AymanNeural",
    },
    "English": {
        " Joe (man - US)":       "en-US-JoeNeural",
        " Jenny (woman - US)":    "en-US-JennyNeural",
        " Ryan (man - GB)":   "en-GB-RyanNeural",
        " Laura (woman - GB)": "en-GB-LauraNeural",
    }
}

voice_label = st.selectbox("Choose the voice", list(VOICES[lang].keys()))
voice_id = VOICES[lang][voice_label]
async def generate_audio(text, voice):
    comminicate = edge_tts.Communicate(text=text, voice=voice)
    audio_chucks = []
    async for chunk in comminicate.stream():
            if chunk["type"] == "audio":
                audio_chucks.append(chunk["data"])
    return b"".join(audio_chucks)
if st.button("convert"):
    if not text:
        st.warning("write your text first")
    else:
        audio_bytes = asyncio.run(generate_audio(text,voice_id))
        st.audio(audio_bytes, format="audio/mp3")