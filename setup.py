#!/usr/bin/env python3
"""
Setup script for AI Blog Assistant
"""

import os
import sys
import subprocess
import shutil

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies!")
        sys.exit(1)

def create_env_file():
    """Create .env file template"""
    env_file = ".env"
    if not os.path.exists(env_file):
        print("🔧 Creating .env file template...")
        with open(env_file, "w") as f:
            f.write("# AI Blog Assistant Configuration\n")
            f.write("# Add your Google Gemini API key here\n")
            f.write("GOOGLE_API_KEY=your_gemini_api_key_here\n")
        print("✅ .env file created!")
        print("⚠️  Please add your Gemini API key to the .env file")
    else:
        print("✅ .env file already exists")

def create_directories():
    """Create necessary directories"""
    directories = ["chroma_db", "uploads", "downloads"]
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"📁 Created directory: {directory}")

def test_imports():
    """Test if all modules can be imported"""
    print("🧪 Testing imports...")
    try:
        import streamlit
        import google.generativeai
        import chromadb
        import PyPDF2
        print("✅ All core modules imported successfully!")
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Please run: pip install -r requirements.txt")
        sys.exit(1)

def main():
    """Main setup function"""
    print("🤖 AI Blog Assistant Setup")
    print("=" * 40)
    
    # Check Python version
    check_python_version()
    
    # Install dependencies
    install_dependencies()
    
    # Test imports
    test_imports()
    
    # Create directories
    create_directories()
    
    # Create .env file
    create_env_file()
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Add your Gemini API key to the .env file")
    print("2. Run: streamlit run complete_app.py")
    print("3. Open: http://localhost:8501")
    print("\n📚 For more information, see README.md")

if __name__ == "__main__":
    main()
