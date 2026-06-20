import streamlit as st

st.set_page_config(
    page_title="Developer Tracker",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Developer Progress Tracker")

st.markdown("""
Welcome to your personal developer dashboard.

Track:

✅ Projects

✅ Coding Hours

✅ Leetcode Progress

✅ Git Commits

✅ Learning Journey

Use the sidebar to navigate.
""")

st.info(
    "Start by adding projects and daily logs."
)