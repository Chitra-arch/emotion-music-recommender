import streamlit as st
import numpy as np
from PIL import Image
from utils.emotion_detector import detect_emotion
from utils.music_mapper import get_music_url, get_therapeutic_music

# Page setup
st.set_page_config(page_title="Emotion Detector", layout="centered")

# Global CSS: increase font sizes for all elements and add spacing
st.markdown("""
<style>
/* Base scaling for the whole app */
html, body, [class*="css"] {
    font-size: 30px !important;          /* Increase base font size */
    line-height: 1.5 !important;
}

/* Title and headings */
h1, .stMarkdown h1 { font-size: 54px !important; }
h2, .stMarkdown h2 { font-size: 45px !important; }
h3, .stMarkdown h3 { font-size: 40px !important; }

/* Widget labels and text */
label, .stRadio, .stSelectbox, .stText, .stMarkdown, .stDataFrame {
    font-size: 35px !important;
}

/* Success/alert boxes */
.stAlert {
    font-size: 30px !important;
}

/* Buttons */
.stButton > button {
    font-size: 30px !important;
    padding: 12px 24px !important;
    border-radius: 8px !important;
}

/* Radio/checkbox options */
div[role="radiogroup"] > label, div[role="checkbox"] > label {
    font-size: 30px !important;
}

/* Inputs and selects */
.stSelectbox div[data-baseweb="select"] > div {
    font-size: 30px !important;
}
.stCameraInput {
    font-size: 35px !important;
}

/* Increase caption and small text */
.css-1v0mbdj, .st-emotion-cache-1v0mbdj {
    font-size: 35px !important;
}

/* Add some breathing room */
.section {
    margin-top: 12px;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🎵 Emotion-Based Music Recommender")
st.write("Choose a mode and let your emotion guide your music.")

# Affirmations for therapeutic emotions
affirmations = {
    "Sad": "You are stronger than you feel right now.",
    "Fearful": "You are safe. You are capable.",
    "Angry": "Take a deep breath. You are in control.",
    "Bored": "Every moment is a chance to grow."
}
therapeutic_emotions = list(affirmations.keys())

# Mode selection
mode = st.radio("🧭 Select Mode", ["Automatic", "Manual"])

# Language selection
language = st.selectbox("🌐 Choose Your Language", [
    'Tamil', 'Telugu', 'Malayalam', 'Kannada', 'Hindi', 'Bengali', 'Marathi',
    'Gujarati', 'Punjabi', 'Urdu', 'Russian', 'French', 'Spanish', 'German', 'English'
])

# Automatic Mode
if mode == "Automatic":
    image_data = st.camera_input("📸 Smile and click to capture your emotion")

    if image_data is not None:
        st.image(image_data, caption="Captured Frame", use_container_width=True)

        # Convert to OpenCV format
        image = Image.open(image_data)
        frame = np.array(image)

        # Emotion detection
        emotion, confidence = detect_emotion(frame)
        st.success(f"Detected Emotion: {emotion} ({confidence}%)")

        # Therapeutic Mode with user choice
        if emotion in therapeutic_emotions:
            st.subheader("🧘 Therapeutic Mode Detected")
            st.markdown(f"💬 *{affirmations[emotion]}*")

            option = st.radio("Choose your preference:", ["Normal Songs", "Therapeutic Songs"])

            if option == "Normal Songs":
                music_url = get_music_url(emotion, language)
                st.components.v1.iframe(music_url, height=480)
            else:
                music_url = get_therapeutic_music(emotion)
                st.components.v1.iframe(music_url, height=480)
                st.video("https://www.youtube.com/embed/5yx6BWlEVcY")  # Relaxing nature sounds
        else:
            music_url = get_music_url(emotion, language)
            st.components.v1.iframe(music_url, height=480)

# Manual Mode
elif mode == "Manual":
    emotion = st.selectbox("🎭 Select Your Emotion", [
        "Happy", "Sad", "Angry", "Fearful", "Neutral", "Surprised", "Disgusted", "Bored"
    ])
    st.success(f"Selected Emotion: {emotion}")

    # Therapeutic Mode with user choice
    if emotion in therapeutic_emotions:
        st.subheader("🧘 Therapeutic Mode Detected")
        st.markdown(f"💬 *{affirmations[emotion]}*")

        option = st.radio("Choose your preference:", ["Normal Songs", "Therapeutic Songs"])

        if option == "Normal Songs":
            music_url = get_music_url(emotion, language)
            st.components.v1.iframe(music_url, height=480)
        else:
            music_url = get_therapeutic_music(emotion)
            st.components.v1.iframe(music_url, height=480)
            st.video("https://www.youtube.com/embed/5yx6BWlEVcY")  # Relaxing nature sounds
    else:
        music_url = get_music_url(emotion, language)
        st.components.v1.iframe(music_url, height=480)
