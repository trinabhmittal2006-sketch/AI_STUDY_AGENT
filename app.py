import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from planner import generate_study_plan
from memory import add_completed_topic, add_score, load_memory
from performance import analyze_performance

st.set_page_config(page_title="AI Study Agent", layout="wide")

st.title("🎓 AI Personal Study Agent")

# Sidebar
st.sidebar.header("Setup Your Goal")

subjects = st.sidebar.text_area("Enter Subjects (comma separated)")
exam_date = st.sidebar.date_input("Exam Date")
hours_per_day = st.sidebar.slider("Hours Available Per Day", 1, 12, 4)

if st.sidebar.button("Generate Study Plan"):
    with st.spinner("Planning your study schedule..."):
        plan = generate_study_plan(subjects, exam_date, hours_per_day)
        st.session_state["plan"] = plan

if "plan" in st.session_state:
    st.subheader("📅 Study Plan")
    st.write(st.session_state["plan"])

# Mark topic complete
st.subheader("✅ Mark Topic as Completed")
topic = st.text_input("Topic Name")

if st.button("Add Completed Topic"):
    add_completed_topic(topic)
    st.success("Topic Added!")

# Add Score
st.subheader("📊 Add Test Score")
subject_score = st.text_input("Subject")
score = st.number_input("Score (%)", 0, 100, 50)

if st.button("Submit Score"):
    add_score(subject_score, score)
    st.success("Score Saved!")

# Performance Analysis
st.subheader("🧠 Performance Analysis")

if st.button("Analyze Performance"):
    result = analyze_performance()
    st.info(result)

# Dashboard
st.subheader("📈 Progress Dashboard")

data = load_memory()

if data["scores"]:
    df = pd.DataFrame(data["scores"])
    fig, ax = plt.subplots()
    ax.bar(df["subject"], df["score"])
    ax.set_ylabel("Score")
    ax.set_title("Performance Overview")
    st.pyplot(fig)
else:
    st.write("No scores yet.")
