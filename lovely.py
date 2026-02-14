import streamlit as st
import random

# Page configuration
st.set_page_config(
    page_title="Be My Valentine? 💝",
    page_icon="💕",
    layout="centered"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #ffeef8 0%, #ffe4e1 100%);
    }
    .stButton>button {
        border-radius: 25px;
        font-size: 20px;
        padding: 15px 40px;
        font-weight: bold;
        transition: all 0.3s;
    }
    .title {
        color: #ff4757;
        text-align: center;
        font-size: 3em;
        font-family: 'Georgia', serif;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 30px;
    }
    .letter {
        background: #fff5f5;
        padding: 40px;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        margin-top: 30px;
        border: 2px solid #ffdde1;
        font-family: 'Georgia', serif;
        line-height: 1.8;
        color: #2d3436;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'pos' not in st.session_state:
    st.session_state.pos = 0
if 'said_yes' not in st.session_state:
    st.session_state.said_yes = False

# Title
st.markdown('<h1 class="title">Will You Be My Valentine? 💕</h1>', unsafe_allow_html=True)

# Pandas GIFs
st.markdown("""
    <div style="text-align: center; margin: 20px 0;">
        <img src="https://media.giphy.com/media/3oriO0OEd9QIDdllqo/giphy.gif" 
             style="border-radius: 20px; max-width: 300px; margin: 10px; box-shadow: 0 10px 20px rgba(0,0,0,0.1);"
             alt="Pandas Kissing">
        <br>
        <img src="https://media.giphy.com/media/l378e6l2S0QHjlgI0/giphy.gif" 
             style="border-radius: 20px; max-width: 250px; margin: 10px; box-shadow: 0 10px 20px rgba(0,0,0,0.1);"
             alt="Pandas in Love">
    </div>
""", unsafe_allow_html=True)

# Buttons section
if not st.session_state.said_yes:
    st.write("")

    # Create a container for buttons
    button_container = st.container()

    with button_container:
        # Use 3 columns for better positioning
        cols = st.columns([1, 1, 1])

        # Position the No button based on state (cycles through positions)
        position = st.session_state.pos % 3

        # Place No button in different columns based on position
        if position == 0:
            with cols[0]:
                st.write("")  # Spacer
                if st.button("No 💔", key=f"no_{st.session_state.pos}"):
                    st.session_state.pos += 1
                    st.rerun()
        elif position == 1:
            with cols[1]:
                st.write("")
                st.write("")  # Extra spacer
                if st.button("No 💔", key=f"no_{st.session_state.pos}"):
                    st.session_state.pos += 1
                    st.rerun()
        else:
            with cols[2]:
                st.write("")
                if st.button("No 💔", key=f"no_{st.session_state.pos}"):
                    st.session_state.pos += 1
                    st.rerun()

        # Yes button always in middle column, lower position
        with cols[1]:
            st.write("")
            if st.button("Yes! ❤️", key="yes_btn"):
                st.session_state.said_yes = True
                st.rerun()

# Show love letter when Yes is clicked
if st.session_state.said_yes:
    st.balloons()

    st.markdown("""
        <div style="text-align: center; font-size: 4em; margin: 20px 0;">
            🎉💕🌹🎊💖🎈🌸💝🎉
        </div>
    """, unsafe_allow_html=True)

    st.markdown("""
            <div class="letter-content">
            <p style="text-align: right; font-style: italic;">Valentine's Day, 2026</p>
            <br>
            <p>My Dearest Love,</p>
            <br>
            <p>From the moment you came into my life, every day has felt like a celebration. You are the sunshine that brightens my mornings, the gentle breeze that soothes my evenings, and the dream that fills my nights.</p>
            <br>
            <p>Your smile is my favorite sight, your laughter is my favorite sound, and your happiness is my favorite goal. With you, I've discovered what it truly means to love and be loved.</p>
            <br>
            <p>This Valentine's Day, I want you to know that you are not just my Valentine for today, but for every day of my life. You are my best friend, my greatest adventure, and my forever love.</p>
            <br>
            <p>Thank you for choosing to say YES - not just to this question, but to us, to our journey, and to our beautiful future together.</p>
            <br>
            <p>I love you more than words can express, more than actions can show, and more than time can measure.</p>
            <br>
            <p style="text-align: right;">Forever and always yours,</p>
            <p style="text-align: right;">Your Cute Baby 💕</p>
            </div>
        """, unsafe_allow_html=True)


    st.markdown("""
        <div style="text-align: center; margin-top: 30px;">
            <img src="https://media.giphy.com/media/3o7qE32p5jzbW7eJqE/giphy.gif" 
                 style="border-radius: 20px; max-width: 200px;"
                 alt="Celebration">
        </div>
        <h2 style="text-align: center; color: #ff6b6b; margin-top: 20px;">
            She Said YES! 💍💕
        </h2>
    """, unsafe_allow_html=True)

st.markdown("""
    <div style="text-align: center; margin-top: 50px; color: #b2bec3; font-size: 0.9em;">
        Made with ❤️ just for you
    </div>
""", unsafe_allow_html=True)