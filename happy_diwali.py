import streamlit as st
import random

st.set_page_config(page_title="Happy Diwali Sister 💖", page_icon="🪔", layout="centered")

# --- Background color ---
page_bg = """
<style>
body {
    background-color: #fff0f5;
    text-align: center;
    font-family: "Comic Sans MS", cursive, sans-serif;
}
button {
    font-size: 20px !important;
    font-weight: bold !important;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# --- Session State ---
if "screen" not in st.session_state:
    st.session_state.screen = 1

# --- Screen 1 ---
if st.session_state.screen == 1:
    st.markdown("<h1 style='color:#ff1493;'>You have 2 minutes and 2 options 😜</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='color:#ff69b4;'>Will you accept my Diwali surprise?</h3>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("💖 Yes"):
            st.session_state.screen = 2
            st.rerun()
    with col2:
        if st.button("😝 No"):
            st.session_state.screen = 1
            st.warning("Haha! Try again 😆")

# --- Screen 2 ---
elif st.session_state.screen == 2:
    st.markdown("<h1 style='color:#ff1493;'>Yay! You said YES 💕</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='color:#ff69b4;'>You're the best sister ever! 💖</h3>", unsafe_allow_html=True)
    if st.button("Next 🎁"):
        st.session_state.screen = 3
        st.rerun()

# --- Screen 3 ---
elif st.session_state.screen == 3:
    st.markdown("<h1 style='color:#ff69b4;'>Here's a special surprise just for you 🎆</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='color:#db7093;'>You're my favorite person in the world! 💫</h3>", unsafe_allow_html=True)
    if st.button("Show the last surprise 💝"):
        st.session_state.screen = 4
        st.rerun()

# --- Screen 4 ---
elif st.session_state.screen == 4:
    st.markdown("<h1 style='color:#ff1493;'>🪔 Happy Diwali My Cute & Lovely Sister 🪔</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='color:#ff69b4;'>May your life be filled with joy, light, and love 🌟</h3>", unsafe_allow_html=True)
    st.balloons()
