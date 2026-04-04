# Mood-Based Music Recommender AI

This project is an AI-powered music recommendation system that suggests songs based on the user's mood and continuously improves using Reinforcement Learning (Q-learning). Unlike traditional static recommender systems, this engine adapts its policy dynamically from user feedback (Likes, Skips, and Listens) to provide highly personalized recommendations.

## Features
- **Dynamic State Space:** Recommendations consider Mood, Time of Day, and the previously played Genre.
- **Reinforcement Learning:** Uses Q-learning to maintain State-Action values and balance exploration (finding new genres you might like) vs exploitation (sticking to your known favorites).
- **Streamlit UI:** A clean, visually pleasing user interface with an integrated feedback loop.
- **Memory:** Saves Q-values to `q_table.json` allowing it to continuously learn over multiple sessions.

## Tech Stack
- **Python 3**
- **Streamlit** for the frontend UI.
- **Pandas** for efficient dataset querying.
- **NumPy** for numerical computations.
- Custom Q-Learning implementation.

## Setup and Installation

1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   streamlit run app.py
   ```

## Using the Application
1. **Context Initialization:** Select your current Mood and the Time of Day from the dropdowns.
2. **Retrieve Recommendation:** Click "Recommend a Song".
3. **Provide Feedback:**
   - **Like (+10):** Tells the AI you strongly approved of the recommendation for that context.
   - **Listen (+2):** Tells the AI it was an acceptable recommendation.
   - **Skip (-5):** Heavily penalizes the AI, teaching it to adjust future recommendations for that context map.

## Project Structure
- `data/songs.csv`: A synthetic mock dataset containing Songs, Moods, Genres, and Energy ratings.
- `app.py`: The main Streamlit entry point handling UI and workflow logic.
- `env.py`: Defines the Environment state structures, available actions, and reward rules.
- `agent.py`: Implementation of the Q-Learning algorithm, utilizing an epsilon-greedy policy.
- `recommend.py`: Acts as the bridge that filters the database catalog based on logic parsed by the Q-learning agent.
