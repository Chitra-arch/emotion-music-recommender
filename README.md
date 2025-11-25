# 🎵 Facial Emotion Recognition-Based Smart Music Recommender

A real-time web application that detects facial emotions using a CNN model and recommends music playlists in multiple languages. Built with **Python, TensorFlow, OpenCV, and Streamlit**.

---

## ✨ Features
- **Automatic Mode**: Capture emotion via webcam → recommend playlist.
- **Manual Mode**: User selects emotion + language manually.
- **Therapeutic Mode**: For negative emotions (Sad, Angry, Fearful, Bored) → plays calming music + affirmations.
- **Multilingual Support**: 15+ languages for playlists.
- **Lightweight Deployment**: Runs smoothly on web and desktop with Streamlit.

---

## 🛠️ Tech Stack
- **Frontend/UI**: Streamlit
- **Backend/Model**: TensorFlow CNN trained on FER2013 dataset
- **Image Processing**: OpenCV
- **Languages**: Python
- **Data**: FER2013 (48×48 grayscale, 7 emotions)

---

## 📂 Project Structure

emotion-music-recommender/ 
│── app.py # Main Streamlit app 
│── utils/ 
│ ├── emotion_detector.py # CNN model inference 
│ ├── music_mapper.py # Map emotions to playlists 
│── assets/ # Screenshots, icons 
│── requirements.txt # Dependencies 
│── README.md # Project documentation


---

## 🚀 Getting Started

### 1. Clone the repo
    ```bash
    git clone https://github.com/your-username/emotion-music-recommender.git
    cd emotion-music-recommender

2. Install dependencies

    pip install -r requirements.txt

3. Run the app

    streamlit run landing.py

📊 Dataset

    FER2013 (Kaggle)

    48×48 grayscale images

    7 emotions: Happy, Sad, Angry, Fearful, Disgusted, Surprised, Neutral

🔮 Future Enhancements
    Integrate Spotify/JioSaavn APIs for richer playlists

    Improve accuracy with ResNet/ViT models

    Add multimodal emotion detection (voice, text, sensors)

👩‍💻 Author

    Chitra S 
    MCA Student, VIT Vellore Aspiring Software Engineer & AI/ML Developer