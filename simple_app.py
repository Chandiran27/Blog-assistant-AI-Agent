import streamlit as st
import os

st.set_page_config(
    page_title="AI Blog Assistant",
    page_icon="📝",
    layout="wide"
)

st.title("🤖 AI Blog Assistant")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("Enter your Gemini API Key:", type="password")
    st.info("Enter your Google Gemini API key to enable AI features")

# Main content
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Upload PDF")
    uploaded_file = st.file_uploader("Choose a PDF file", type=['pdf'])
    if uploaded_file is not None:
        st.success(f"File uploaded: {uploaded_file.name}")

with col2:
    st.subheader("🎥 YouTube Video")
    youtube_url = st.text_input("Enter YouTube URL:")
    if youtube_url:
        st.info(f"URL entered: {youtube_url}")

# Chat interface
st.markdown("---")
st.subheader("💬 Chat with AI")

user_input = st.text_area("Enter your message or blog request:", height=100)

col1, col2, col3 = st.columns(3)
with col1:
    if st.button("🚀 Generate Blog"):
        if api_key:
            st.success("Blog generation feature will be available once all dependencies are installed!")
        else:
            st.error("Please enter your Gemini API key first!")

with col2:
    if st.button("🔍 Search Knowledge"):
        st.info("Knowledge search feature will be available once all dependencies are installed!")

with col3:
    if st.button("🗑️ Clear Chat"):
        st.info("Chat cleared!")

# Status
st.markdown("---")
st.info("✅ Basic app is running! Advanced features will be enabled once all dependencies are properly installed.")
