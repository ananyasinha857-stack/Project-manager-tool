import streamlit as st
import pandas as pd
from database import add_daily_log, get_daily_logs

st.title("📅 Daily Developer Log")

with st.form("daily_form"):

    log_date = st.date_input("Date")

    coding_hours = st.number_input(
        "Coding Hours",
        0.0,
        24.0,
        0.0
    )

    leetcode_solved = st.number_input(
        "Leetcode Problems Solved",
        0,
        100,
        0
    )

    git_commits = st.number_input(
        "Git Commits",
        0,
        100,
        0
    )

    skill = st.text_input(
        "New Skill Learned"
    )

    submitted = st.form_submit_button(
        "Add Daily Log"
    )

    if submitted:

        add_daily_log(
            str(log_date),
            coding_hours,
            leetcode_solved,
            git_commits,
            skill
        )

        st.success("Daily Log Added!")

st.divider()

logs = get_daily_logs()

if logs:

    df = pd.DataFrame(
        logs,
        columns=[
            "ID",
            "Date",
            "Coding Hours",
            "Leetcode",
            "Git Commits",
            "Skill Learned"
        ]
    )

    st.dataframe(
        df,
        use_container_width=True
    )

else:
    st.info("No logs available.")