# 🎵 Mood-Based AI Music Recommender

### Built by **PLM Devs** 🚀

An industry-level, professional AI-powered music recommendation system that uses **Reinforcement Learning (Q-Learning)** to provide personalized song suggestions based on your mood, time of day, and history.

---

## 🎯 Problem Statement
Users often struggle to find music that matches their current mood. Traditional recommendation systems rely on static algorithms that don't adapt to real-time user behavior or evolving preferences.

## 🧠 Our Solution
**PLM Devs** built an intelligent, adaptive engine that:
1.  **Detects Mood:** Using NLP and Voice analysis to understand the user's emotional state.
2.  **Learns Dynamically:** Employs **Reinforcement Learning (Q-Learning)** to refine its logic based on user feedback (`Like`, `Skip`, `Listen`).
3.  **Personalizes Experience:** Every user gets a unique AI "Brain" that grows more accurate the more it's used.
4.  **Engages with Data:** Real-time analytics, friend match-making, and productivity tools integrated into a single dashboard.

---

## 🔥 Key Features

- **🧠 Personalized RL Agent:** Uses a Q-Learning algorithm that learns from your feedback (Like, Skip, Listen) to improve recommendations over time.
- **🎙️ Advanced Mood Detection:**
  - **NLP Text Analysis:** Type how you feel, and the AI detects your mood using sentiment analysis.
  - **Voice Recognition:** Speak your mood directly into the app.
- **🤝 AI Friend Match:** Compare your musical DNA with friends! The system analyzes Q-Tables to find your "Music Taste Match %".
- **📈 Intelligence Dashboard:** Real-time visualization of the AI's "Brain" (Q-Table Heatmaps) using Plotly.
- **🛡️ God Mode (Admin Portal):** Secret administrative access (`admin_plm`) to monitor all users, reset data, and inject new songs into the database.
- **⏱️ Productivity Power-Ups:** Integrated Pomodoro Timer for 'Focus' and 'Relaxed' sessions.
- **🗂️ Smart Session Queue:** Automatically builds a playlist in the sidebar based on your positive interactions.
- **🌙 Premium Dark Aesthetic:** A sleek, glassmorphic UI designed for a modern user experience.

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **AI/ML:** Reinforcement Learning (Q-Learning), VaderSentiment (NLP)
- **Data:** Pandas, NumPy
- **Visuals:** Plotly, CSS-Glassmorphism
- **Speech:** SpeechRecognition API

---

## 🚀 How to Run Locally

1. **Clone the repository** (or download the files).
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

---

## 📂 Project Structure

- `app.py`: Main entry point and UI logic.
- `agent.py`: Q-Learning AI Agent logic.
- `env.py`: Reinforcement Learning environment definition.
- `recommend.py`: Recommendation engine and filtering logic.
- `nlp_engine.py`: Text sentiment and speech-to-text processing.
- `dashboard.py`: Analytics rendering logic.
- `data/songs.csv`: The music database.
- `q_table_{username}.json`: Memory files for each user.

---

## 🛡️ Admin Access
To access the God Mode dashboard, enter **`admin_plm`** as your username on the login screen.

---

### Developed with ❤️ by PLM Devs
