#!/bin/bash

# AI Blog Assistant Deployment Script
# This script helps set up and deploy the AI Blog Assistant

echo "🤖 AI Blog Assistant Deployment Script"
echo "======================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check Python version
python_version=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
required_version="3.8"

if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "❌ Python version $python_version is too old. Please install Python 3.8+"
    exit 1
fi

echo "✅ Python $python_version detected"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Check if .env file exists
if [ ! -f .env ]; then
    echo "🔑 Creating .env file..."
    echo "# AI Blog Assistant Environment Variables" > .env
    echo "GOOGLE_API_KEY=your_gemini_api_key_here" >> .env
    echo "⚠️ Please edit .env file and add your Google Gemini API key"
else
    echo "✅ .env file already exists"
fi

# Create necessary directories
echo "📁 Creating necessary directories..."
mkdir -p chroma_db
mkdir -p temp
mkdir -p uploads

# Set permissions
echo "🔐 Setting permissions..."
chmod +x deploy.sh

echo ""
echo "🎉 Setup completed successfully!"
echo ""
echo "📋 Next steps:"
echo "1. Edit .env file and add your Google Gemini API key"
echo "2. Run: source venv/bin/activate"
echo "3. Run: streamlit run app.py"
echo ""
echo "🌐 The application will be available at: http://localhost:8501"
echo ""
echo "🚀 For deployment to Streamlit Cloud:"
echo "1. Push your code to GitHub"
echo "2. Go to https://share.streamlit.io"
echo "3. Connect your repository"
echo "4. Set the path to app.py"
echo "5. Add GOOGLE_API_KEY as a secret"
echo "6. Deploy!"
echo ""
echo "📖 For more information, see README.md"
