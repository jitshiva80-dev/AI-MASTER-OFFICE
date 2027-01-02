import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="AI MASTER OFFICE",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI MASTER OFFICE")
st.subheader("AI OFFICE CONTROL ROOM")

st.write("Central Command Dashboard")

st.divider()

agents = [
    "AI Manager",
    "Research Agent",
    "Script Writer",
    "Voice Agent",
    "Video Creator",
    "Video Editor",
    "Publishing Agent",
    "Analytics Agent"
]

st.header("⚙️ AGENT CONTROL CENTER")

cols = st.columns(4)

for i, agent in enumerate(agents):
    with cols[i % 4]:
        st.info(f"🤖 {agent}")
        st.caption("Status: Ready")

st.divider()

st.header("🌐 SOCIAL MEDIA DEPARTMENT")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("▶️ YouTube")
    st.write("Content workflow")

with col2:
    st.subheader("📸 Instagram")
    st.write("Content workflow")

with col3:
    st.subheader("📘 Facebook")
    st.write("Content workflow")

st.divider()

st.header("📊 OFFICE ACTIVITY")

st.write("Office Status: Initialized")
st.write("Date:", datetime.now().strftime("%d-%m-%Y"))

st.success("AI MASTER OFFICE CONTROL ROOM LOADED")
