import streamlit as st
import pandas as pd
import plotly.express as px

from database import get_projects, get_daily_logs

st.title("📊 Analytics Dashboard")

projects = get_projects()
logs = get_daily_logs()

if not projects and not logs:
    st.warning("Please add some data first.")
    st.stop()

project_df = pd.DataFrame(
    projects,
    columns=[
        "ID", "Name", "Status",
        "Start Date", "Deadline",
        "Priority", "Progress",
        "Technologies",
        "GitHub", "Notes"
    ]
)

log_df = pd.DataFrame(
    logs,
    columns=[
        "ID", "Date",
        "Coding Hours",
        "Leetcode",
        "Git Commits",
        "Skill Learned"
    ]
)

# KPIs

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Projects",
    len(project_df)
)

col2.metric(
    "Completed Projects",
    len(project_df[
        project_df["Status"] == "Completed"
    ])
)

col3.metric(
    "Total Coding Hours",
    round(
        log_df["Coding Hours"].sum(), 1
    )
)

col4.metric(
    "Leetcode Solved",
    int(
        log_df["Leetcode"].sum()
    )
)

st.divider()

# Coding Hours Trend

fig = px.line(
    log_df,
    x="Date",
    y="Coding Hours",
    markers=True,
    title="Coding Hours Trend"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# Project Status Distribution

fig2 = px.pie(
    project_df,
    names="Status",
    title="Project Status Distribution"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# Leetcode Trend

fig3 = px.bar(
    log_df,
    x="Date",
    y="Leetcode",
    title="Leetcode Problems Solved"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)