import streamlit as st
import os
import tempfile
import google.generativeai as genai
from PyPDF2 import PdfReader
import requests
import re
import json
import pickle
from datetime import datetime
from typing import Optional

# Storage paths
STORAGE_DIR = "app_storage"
KNOWLEDGE_FILE = os.path.join(STORAGE_DIR, "knowledge_base.json")
CHAT_FILE = os.path.join(STORAGE_DIR, "chat_history.json")
UPLOADED_FILES_DIR = os.path.join(STORAGE_DIR, "uploaded_files")

# Create storage directories
def create_storage_directories():
    """Create necessary directories for persistent storage"""
    os.makedirs(STORAGE_DIR, exist_ok=True)
    os.makedirs(UPLOADED_FILES_DIR, exist_ok=True)

# Load data from storage
def load_knowledge_base():
    """Load knowledge base from JSON file"""
    try:
        if os.path.exists(KNOWLEDGE_FILE):
            with open(KNOWLEDGE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        st.error(f"Error loading knowledge base: {str(e)}")
    return []

def load_chat_history():
    """Load chat history from JSON file"""
    try:
        if os.path.exists(CHAT_FILE):
            with open(CHAT_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        st.error(f"Error loading chat history: {str(e)}")
    return []

# Save data to storage
def save_knowledge_base(knowledge_base):
    """Save knowledge base to JSON file"""
    try:
        with open(KNOWLEDGE_FILE, 'w', encoding='utf-8') as f:
            json.dump(knowledge_base, f, ensure_ascii=False, indent=2)
    except Exception as e:
        st.error(f"Error saving knowledge base: {str(e)}")

def save_chat_history(chat_history):
    """Save chat history to JSON file"""
    try:
        with open(CHAT_FILE, 'w', encoding='utf-8') as f:
            json.dump(chat_history, f, ensure_ascii=False, indent=2)
    except Exception as e:
        st.error(f"Error saving chat history: {str(e)}")

# Save uploaded file
def save_uploaded_file(uploaded_file, file_type):
    """Save uploaded file to storage directory"""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{file_type}_{timestamp}_{uploaded_file.name}"
        filepath = os.path.join(UPLOADED_FILES_DIR, filename)
        
        with open(filepath, 'wb') as f:
            f.write(uploaded_file.getbuffer())
        
        return filepath
    except Exception as e:
        st.error(f"Error saving uploaded file: {str(e)}")
        return None

# Configure Gemini API
def setup_gemini(api_key):
    genai.configure(api_key=api_key)
    return genai.GenerativeModel('gemini-1.5-flash')

# PDF Parser
def parse_pdf(uploaded_file):
    try:
        pdf_reader = PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        st.error(f"Error parsing PDF: {str(e)}")
        return None

# YouTube Transcript (simplified)
def get_youtube_transcript(url):
    try:
        # Extract video ID
        video_id = re.search(r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)', url)
        if video_id:
            video_id = video_id.group(1)
            # For now, return a placeholder - you can implement full transcription later
            return f"Transcript placeholder for video {video_id}. This would contain the actual transcript."
        return None
    except Exception as e:
        st.error(f"Error getting transcript: {str(e)}")
        return None

# Blog Generator
def generate_blog(prompt, context, model):
    try:
        full_prompt = f"""
        Based on the following context and user request, generate a comprehensive blog post.
        
        Context: {context}
        
        User Request: {prompt}
        
        Please generate a well-structured blog post with:
        - Engaging introduction
        - Clear sections with headings
        - Informative content
        - Professional tone
        - Conclusion
        
        Make it informative and engaging for readers.
        """
        
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        st.error(f"Error generating blog: {str(e)}")
        return None

# Main App
def main():
    st.set_page_config(
        page_title="AI Blog Assistant",
        page_icon="📝",
        layout="wide"
    )

    # Create storage directories
    create_storage_directories()

    st.title("🤖 AI Blog Assistant")
    st.markdown("---")

    # Initialize session state with persistent data
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = load_chat_history()
    if 'knowledge_base' not in st.session_state:
        st.session_state.knowledge_base = load_knowledge_base()

    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuration")
        api_key = st.text_input("Enter your Gemini API Key:", type="password")
        
        if api_key:
            try:
                model = setup_gemini(api_key)
                st.success("✅ API Key configured successfully!")
            except Exception as e:
                st.error(f"❌ Error configuring API: {str(e)}")
                model = None
        else:
            st.warning("⚠️ Please enter your Gemini API key")
            model = None

        # Knowledge base info
        st.markdown("---")
        st.subheader("📚 Knowledge Base")
        st.write(f"Documents loaded: {len(st.session_state.knowledge_base)}")
        
        # Show stored documents
        if st.session_state.knowledge_base:
            st.write("**Stored Documents:**")
            for i, doc in enumerate(st.session_state.knowledge_base):
                st.write(f"• {doc['type'].upper()}: {doc['name']}")

    # Main content
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📄 Upload PDF")
        uploaded_file = st.file_uploader("Choose a PDF file", type=['pdf'])
        if uploaded_file is not None and st.button("Process PDF"):
            with st.spinner("Processing PDF..."):
                text = parse_pdf(uploaded_file)
                if text:
                    # Save file to storage
                    saved_path = save_uploaded_file(uploaded_file, "pdf")
                    
                    # Add to knowledge base
                    doc_entry = {
                        'type': 'pdf',
                        'name': uploaded_file.name,
                        'content': text[:1000] + "..." if len(text) > 1000 else text,
                        'full_content': text,
                        'file_path': saved_path,
                        'uploaded_at': datetime.now().isoformat()
                    }
                    
                    st.session_state.knowledge_base.append(doc_entry)
                    save_knowledge_base(st.session_state.knowledge_base)
                    st.success(f"✅ PDF processed and saved to knowledge base!")

    with col2:
        st.subheader("🎥 YouTube Video")
        youtube_url = st.text_input("Enter YouTube URL:")
        if youtube_url and st.button("Process YouTube"):
            with st.spinner("Processing YouTube video..."):
                transcript = get_youtube_transcript(youtube_url)
                if transcript:
                    doc_entry = {
                        'type': 'youtube',
                        'name': youtube_url,
                        'content': transcript[:1000] + "..." if len(transcript) > 1000 else transcript,
                        'full_content': transcript,
                        'uploaded_at': datetime.now().isoformat()
                    }
                    
                    st.session_state.knowledge_base.append(doc_entry)
                    save_knowledge_base(st.session_state.knowledge_base)
                    st.success("✅ YouTube transcript saved to knowledge base!")

    # Chat interface
    st.markdown("---")
    st.subheader("💬 Generate Blog")

    user_input = st.text_area("Enter your blog request or topic:", 
                             placeholder="e.g., 'Generate a blog about AI trends' or 'Write about the future of technology'",
                             height=100)

    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🚀 Generate Blog", type="primary"):
            if not api_key:
                st.error("❌ Please enter your Gemini API key first!")
            elif not user_input:
                st.error("❌ Please enter a blog request!")
            else:
                with st.spinner("Generating your blog..."):
                    # Combine knowledge base content
                    context = ""
                    if st.session_state.knowledge_base:
                        context = "\n\n".join([f"{doc['type'].upper()}: {doc['full_content']}" 
                                             for doc in st.session_state.knowledge_base])
                    
                    # Generate blog
                    blog_content = generate_blog(user_input, context, model)
                    
                    if blog_content:
                        chat_entry = {
                            'user': user_input,
                            'assistant': blog_content,
                            'timestamp': datetime.now().isoformat()
                        }
                        st.session_state.chat_history.append(chat_entry)
                        save_chat_history(st.session_state.chat_history)
                        st.success("✅ Blog generated and saved!")

    with col2:
        if st.button("🔍 Search Knowledge"):
            if st.session_state.knowledge_base:
                st.write("📚 Knowledge Base Contents:")
                for i, doc in enumerate(st.session_state.knowledge_base):
                    with st.expander(f"{doc['type'].upper()}: {doc['name']} (Uploaded: {doc['uploaded_at'][:10]})"):
                        st.write(doc['full_content'])
            else:
                st.info("No documents in knowledge base yet.")

    with col3:
        if st.button("🗑️ Clear All"):
            st.session_state.chat_history = []
            st.session_state.knowledge_base = []
            save_chat_history([])
            save_knowledge_base([])
            st.success("✅ Chat and knowledge base cleared!")

    # Display generated blogs
    if st.session_state.chat_history:
        st.markdown("---")
        st.subheader("📝 Generated Blogs")
        
        for i, chat in enumerate(st.session_state.chat_history):
            timestamp = chat.get('timestamp', 'Unknown')
            date_str = timestamp[:10] if timestamp != 'Unknown' else 'Unknown'
            
            with st.expander(f"Blog {i+1}: {chat['user'][:50]}... (Generated: {date_str})"):
                st.write("**Your Request:**")
                st.write(chat['user'])
                st.write("**Generated Blog:**")
                st.write(chat['assistant'])
                
                # Download button
                blog_text = f"Request: {chat['user']}\n\nGenerated Blog:\n{chat['assistant']}"
                st.download_button(
                    label=f"📥 Download Blog {i+1}",
                    data=blog_text,
                    file_name=f"blog_{i+1}_{date_str}.txt",
                    mime="text/plain"
                )

    # Status
    st.markdown("---")
    if api_key and model:
        st.success("✅ Full AI Blog Assistant is ready! Upload PDFs, add YouTube videos, and generate amazing blogs!")
        st.info("💾 All data is automatically saved and will persist when you restart the app!")
    else:
        st.info("ℹ️ Enter your Gemini API key to enable blog generation features.")

if __name__ == "__main__":
    main()
