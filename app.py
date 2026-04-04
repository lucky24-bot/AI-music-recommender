import streamlit as st
import time
import os
import glob
import pandas as pd
from env import MusicEnv
from agent import QLearningAgent
from recommend import Recommender
from nlp_engine import NLPEngine
from dashboard import render_dashboard

st.set_page_config(page_title="PLM Devs AI Recommender", page_icon="🎵", layout="wide")




st.markdown("""
<style>
    .song-box {
        background: rgba(30, 215, 96, 0.08);
        border: 1px solid rgba(255,255,255,0.1);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        padding: 25px;
        border-radius: 16px;
        border-left: 6px solid #1DB954;
        color: white;
        text-align: center;
        margin-bottom: 25px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        transition: transform 0.3s ease;
    }
    .song-box:hover {
        transform: translateY(-5px);
    }
    .title-text {
        text-align: center;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #1DB954, #FFFFFF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Circular', 'Helvetica Neue', sans-serif;
        padding-bottom: 10px;
    }
    .stTabs [data-baseweb="tab-list"] { gap: 20px; }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background-color: transparent;
        border-radius: 8px 8px 0px 0px;
        padding: 10px 16px;
        font-size: 1.1rem;
    }
</style>
""", unsafe_allow_html=True)

# ----------------- SESSION STATE -----------------
if 'logged_in' not in st.session_state: st.session_state.logged_in = False
if 'is_admin' not in st.session_state: st.session_state.is_admin = False
if 'username' not in st.session_state: st.session_state.username = None

if 'env' not in st.session_state: st.session_state.env = MusicEnv()
if 'nlp' not in st.session_state: st.session_state.nlp = NLPEngine()
if 'recommender' not in st.session_state: st.session_state.recommender = Recommender()

if 'last_genre' not in st.session_state: st.session_state.last_genre = 'None'
if 'current_songs' not in st.session_state: st.session_state.current_songs = []
if 'playlist_queue' not in st.session_state: st.session_state.playlist_queue = []
if 'current_state' not in st.session_state: st.session_state.current_state = None
if 'current_action' not in st.session_state: st.session_state.current_action = None
if 'feedback_given' not in st.session_state: st.session_state.feedback_given = False

# Timer variables
if 'timer_active' not in st.session_state: st.session_state.timer_active = False
if 'timer_duration' not in st.session_state: st.session_state.timer_duration = 0


# ----------------- LOGIN SYSTEM -----------------
if not st.session_state.logged_in:
    st.markdown("<h1 class='title-text'>🎵 Welcome to PLM Devs Music AI</h1>", unsafe_allow_html=True)
    st.write("---")
    
    col_l, col_m, col_r = st.columns([1,2,1])
    with col_m:
        st.subheader("Login / Create Profile")
        st.write("Every user gets their own personalized AI Brain! 🧠")
        username_input = st.text_input("Enter your Username / Name:")
        
        if st.button("Enter Dashboard", use_container_width=True):
            if username_input.strip() == "admin_plm":
                st.session_state.is_admin = True
                st.session_state.logged_in = True
                st.rerun()
            elif username_input.strip() != "":
                st.session_state.username = username_input.strip()
                st.session_state.agent = QLearningAgent(actions=st.session_state.env.get_actions(), username=st.session_state.username)
                st.session_state.is_admin = False
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Please enter a valid name.")
    st.stop()


# ----------------- ADMIN DASHBOARD -----------------
if st.session_state.is_admin:
    st.markdown("<h1 class='title-text'>🛡️ PLM Devs God Mode</h1>", unsafe_allow_html=True)
    if st.button("🚪 Exit God Mode", type="primary"):
        st.session_state.logged_in = False
        st.session_state.is_admin = False
        st.rerun()
        
    st.write("---")
    st.header("1. Global AI Matrices")
    
    files = glob.glob("q_table_*.json")
    if not files:
        st.info("No user data recorded yet.")
    else:
        st.write(f"Total Active User Brains: **{len(files)}**")
        for file in files:
            user_n = file.replace("q_table_", "").replace(".json", "")
            with st.expander(f"View Q-Table for {user_n}"):
                ag = QLearningAgent(actions=st.session_state.env.get_actions(), username=user_n)
                st.json(ag.q_table)
                st.markdown(f"**Delete Profile {user_n}?**")
                if st.button(f"Delete {user_n}", key=f"del_{user_n}"):
                    os.remove(file)
                    st.success("Deleted!")
                    st.rerun()

    st.write("---")
    st.header("2. Catalog Expansion (Inject Songs)")
    st.write("Add new tracks straight into the `songs.csv` database.")
    
    with st.form("add_song_form"):
        new_song = st.text_input("Song Name")
        new_mood = st.selectbox("Mood", st.session_state.env.moods)
        new_genre = st.selectbox("Genre", st.session_state.env.get_actions())
        new_energy = st.number_input("Energy Level (0.0 to 1.0)", min_value=0.0, max_value=1.0, value=0.5)
        new_lang = st.selectbox("Language", ["Hindi", "English"])
        new_url = st.text_input("YouTube URL (Optional)")
        
        submitted = st.form_submit_button("Add to Universe")
        if submitted:
            new_row = f"\n{new_song},{new_mood},{new_genre},{new_energy},{new_lang},{new_url}"
            with open("data/songs.csv", "a", encoding="utf-8") as f:
                f.write(new_row)
            st.success("Successfully injected into global AI model!")
            st.session_state.recommender = Recommender() # reload data
            
    st.stop()


# ----------------- QUEUE SIDEBAR -----------------
with st.sidebar:
    st.header("🗂️ My Session Queue")
    st.write("Continuously expanding playlist based on your positive feedback.")
    if len(st.session_state.playlist_queue) == 0:
        st.info("Queue is empty. Like a song to add it!")
    else:
        for item in st.session_state.playlist_queue[::-1]:
            st.markdown(f"- 🎵 **{item}**")

# ----------------- MAIN APP TABS -----------------
st.markdown("<h1 class='title-text'>🎵 Mood-Based AI Music Recommender</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size: 1.2rem;'>By <b>PLM Devs</b> 🚀</p>", unsafe_allow_html=True)

tab1, tab4, tab2, tab3 = st.tabs(["🎧 Recommender Core", "🤝 Taste Match", "📈 Analytics", "⚙️ Account Info"])

# -- TAB: Account --
with tab3:
    st.header(f"Account: {st.session_state.username}")
    st.write("You are currently using your uniquely trained Reinforcement Learning agent.")
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.current_songs = []
        st.session_state.playlist_queue = []
        st.session_state.current_state = None
        st.rerun()

# -- TAB: Analytics --
with tab2:
    render_dashboard(st.session_state.agent)

# -- TAB: Taste Match --
with tab4:
    st.header("🤝 AI Friend Match")
    st.write("Blend your music taste mathematically with another user based on your AI Q-Tables!")
    
    files = glob.glob("q_table_*.json")
    users = [f.replace("q_table_", "").replace(".json", "") for f in files if "admin" not in f]
    
    if len(users) < 2:
        st.info("You need at least 2 users logged into this system to compare tastes. Ask a friend to log in from this machine!")
    else:
        friend_choice = st.selectbox("Select a friend to match with:", [u for u in users if u != st.session_state.username])
        
        if st.button("Calculate Match %", type="primary"):
            friend_agent = QLearningAgent(actions=st.session_state.env.get_actions(), username=friend_choice)
            my_table = st.session_state.agent.q_table
            f_table = friend_agent.q_table
            
            common_states = set(my_table.keys()).intersection(set(f_table.keys()))
            if not common_states:
                st.warning("Not enough overlapping listening sessions.")
            else:
                matches = 0
                for state_key in common_states:
                    my_best = max(my_table[state_key], key=my_table[state_key].get)
                    f_best = max(f_table[state_key], key=f_table[state_key].get)
                    if my_best == f_best:
                        matches += 1
                
                match_pct = int((matches / len(common_states)) * 100)
                st.success(f"### 🎉 You and {friend_choice} are a {match_pct}% Match!")
                if match_pct > 50:
                    st.write("You both share a deep connection in mood responses!")
                else:
                    st.write("Opposites attract!")

# -- TAB: Main Recommender Core --
with tab1:
    st.write("---")
    
    ui_col1, ui_col2 = st.columns([2, 1])
    
    with ui_col1:
        input_mode = st.radio("How would you like to express your mood?", 
                              ["📝 Text/Sentence", "🎤 Voice Audio", "⬇️ Select Dropdown"], horizontal=True)
                              
        detected_mood = "Focus" 
        
        if input_mode == "⬇️ Select Dropdown":
            detected_mood = st.selectbox("Select Mood:", st.session_state.env.moods)
        
        elif input_mode == "📝 Text/Sentence":
            user_text = st.text_area("Tell the AI how your day is going...", placeholder="E.g., I had an amazing day at work but now I just want to chill.")
            if user_text:
                detected_mood = st.session_state.nlp.detect_mood_from_text(user_text)
                st.info(f"🧠 AI Detected Mood: **{detected_mood}**")
                
        elif input_mode == "🎤 Voice Audio":
            audio_val = st.audio_input("Record a voice note about your mood")
            if audio_val is not None:
                with st.spinner("Transcribing..."):
                    text = st.session_state.nlp.transcribe_audio(audio_val)
                if text:
                    st.success(f"You said: '{text}'")
                    detected_mood = st.session_state.nlp.detect_mood_from_text(text)
                    st.info(f"🧠 AI Detected Mood: **{detected_mood}**")
                else:
                    st.warning("Could not understand audio. Defaulting to Focus.")

    with ui_col2:
        time_of_day = st.selectbox("Time of Day", st.session_state.env.times_of_day)
        language = st.selectbox("Language Preference", ["Hindi", "English"])
        
    st.write("")
    
    # POMODORO UI BLOCK
    if detected_mood in ['Focus', 'Relaxed']:
        with st.expander("⏱️ Pomodoro / Productivity Timer"):
            c1, c2 = st.columns(2)
            mins_to_set = c1.number_input("Duration (minutes)", min_value=1, max_value=120, value=25)
            if c2.button("Start Timer"):
                st.session_state.timer_active = True
                st.session_state.timer_duration = mins_to_set * 60
                
            if st.session_state.timer_active:
                st.warning("Timer is running! (Visual demonstration)")
                if st.button("Stop Timer"):
                    st.session_state.timer_active = False
                    st.rerun()
                st.info(f"Time remaining: {mins_to_set} minutes. Focus on your work while listening to the AI suggestions below!")
    
    st.write("")
    if st.button("🎧 Get AI Recommendations", use_container_width=True, type="primary"):
        st.session_state.feedback_given = False
        state = st.session_state.env.get_state(detected_mood, time_of_day, st.session_state.last_genre)
        st.session_state.current_state = state
        action = st.session_state.agent.choose_action(state)
        st.session_state.current_action = action
        
        songs = st.session_state.recommender.recommend_songs(detected_mood, action, language, n=3)
        st.session_state.current_songs = songs
        st.rerun() # Refresh to allow CSS background to trigger immediately
        
    if st.session_state.current_songs:
        st.divider()
        quote = st.session_state.nlp.generate_quote(detected_mood)
        st.markdown(f"<div style='text-align: center; border-radius: 8px; border: 1px solid rgba(255,255,255,0.2); padding: 15px; margin-bottom: 25px; background: rgba(0,0,0,0.5); backdrop-filter: blur(5px);'><p style='font-style: italic; color: #1DB954; font-size: 1.25rem; font-weight: 500; margin: 0;'>{quote}</p></div>", unsafe_allow_html=True)
        
        c_state = st.session_state.current_state
        st.markdown(f"### 🎶 AI Recommended for: {c_state.replace('_', ' | ') if c_state else 'Unknown'}")
        
        for i, song in enumerate(st.session_state.current_songs):
            spotify_url = f"https://open.spotify.com/search/{song['Song'].replace(' ', '%20')}"
            st.markdown(f"""
            <div class="song-box">
                <h2>{song['Song']}</h2>
                <p><b>Mood:</b> {song['Mood']} &nbsp; | &nbsp; <b>Genre:</b> {song['Genre']} &nbsp; | &nbsp; <b>Language:</b> {song.get('Language', 'English')}</p>
                <a href="{spotify_url}" target="_blank" style="display:inline-block; margin-top:10px; padding: 10px 15px; background-color: #1DB954; color: white; text-decoration: none; border-radius: 20px; font-weight: bold;">🎧 Play on Spotify</a>
            </div>
            """, unsafe_allow_html=True)
            if 'URL' in song and song['URL'] and i == 0:
                st.video(song['URL'])

        with st.expander("🤖 Why did the AI choose this? (xAI)"):
            c_action = st.session_state.current_action
            q_val = st.session_state.agent.get_q_value(c_state, c_action)
            st.write(f"The AI mathematical agent chose **{c_action}** because historically, when you are in the state `{c_state}`, this genre has accumulated a Priority Score of **{q_val:.2f}** based on your past likes (+10) and skips (-5).")
            st.write("Giving feedback below will directly alter this score for future suggestions!")

        st.markdown("### Feedback for the primary genre recommended 👇")
        
        if not st.session_state.feedback_given:
            f_col1, f_col2, f_col3 = st.columns(3)
            
            with f_col1:
                if st.button("👍 Like (+10)", use_container_width=True):
                    reward = st.session_state.env.get_reward('like')
                    feedback = "like"
            with f_col2:
                if st.button("🎧 Listen (+2)", use_container_width=True):
                    reward = st.session_state.env.get_reward('listen')
                    feedback = "listen"
            with f_col3:
                if st.button("⏭️ Skip (-5)", use_container_width=True):
                    reward = st.session_state.env.get_reward('skip')
                    feedback = "skip"

            if 'reward' in locals():
                state = st.session_state.current_state
                action = st.session_state.current_action
                next_state = st.session_state.env.get_state(detected_mood, time_of_day, action)
                
                st.session_state.agent.learn(state, action, reward, next_state)
                st.session_state.last_genre = action
                st.session_state.feedback_given = True
                
                if reward > 0:
                    for s in st.session_state.current_songs:
                        st.session_state.playlist_queue.append(s['Song'])
                    st.success(f"Feedback recorded: {feedback.capitalize()} (Reward: {reward}). **Songs added to your Sidebar Queue!**")
                else:
                    st.success(f"Feedback recorded: {feedback.capitalize()} (Reward: {reward})")
                    
                st.info("The AI has updated his Q-table matrix in the Dashboard!")
                time.sleep(2)
                st.rerun()
        else:
            st.success("Feedback already recorded for this session. Get new recommendations!")
