import streamlit as st
import pandas as pd
from database import add_project, get_projects

st.title("📁 Project Tracker")

with st.form("project_form"):

    name = st.text_input("Project Name")

    status = st.selectbox(
        "Status",
        ["Not Started", "In Progress", "Completed"]
    )

    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input("Start Date")

    with col2:
        deadline = st.date_input("Deadline")

    priority = st.selectbox(
        "Priority",
        ["Low", "Medium", "High"]
    )

    progress = st.slider(
        "Progress %",
        0, 100, 0
    )

    technologies = st.text_input(
        "Technologies Used"
    )

    github_link = st.text_input(
        "GitHub Repository Link"
    )

    notes = st.text_area("Notes")

    submitted = st.form_submit_button(
        "Add Project"
    )

    if submitted:

        add_project(
            name,
            status,
            str(start_date),
            str(deadline),
            priority,
            progress,
            technologies,
            github_link,
            notes
        )

        st.success("Project Added Successfully!")

st.divider()

st.subheader("All Projects")

projects = get_projects()

if projects:

    df = pd.DataFrame(
        projects,
        columns=[
            "ID",
            "Name",
            "Status",
            "Start Date",
            "Deadline",
            "Priority",
            "Progress",
            "Technologies",
            "GitHub",
            "Notes"
        ]
    )

    st.dataframe(
        df,
        use_container_width=True
    )

else:
    st.info("No projects added yet.")