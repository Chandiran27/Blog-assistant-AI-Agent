# 🤖 AI Blog Assistant

A powerful AI-powered blog generation tool that creates comprehensive blog posts from PDF documents and YouTube videos using Google Gemini AI.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)
![Gemini AI](https://img.shields.io/badge/Gemini%20AI-2.5+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🌟 Features

- **📄 PDF Processing**: Extract and analyze text from uploaded PDF documents
- **🎥 YouTube Integration**: Process YouTube videos and extract transcripts
- **🤖 AI Blog Generation**: Create engaging blog posts using Google Gemini 2.5
- **📚 Knowledge Base**: Store and manage processed content for future reference
- **💬 Interactive Chat**: Generate blogs through natural language requests
- **📥 Download Functionality**: Save generated blogs as text files
- **🎨 Modern UI**: Clean and intuitive Streamlit interface

## 🚀 Live Demo

**Try the AI Blog Assistant online:** [Demo Link](https://your-username.github.io/blog-assistant)

## 📋 Prerequisites

- Python 3.8 or higher
- Google Gemini API key
- Internet connection

## 🛠️ Installation

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/blog-assistant.git
cd blog-assistant
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Get Your Gemini API Key
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key (starts with "AIza...")

### 4. Run the Application
```bash
streamlit run complete_app.py
```

The app will be available at: `http://localhost:8501`

## 🎯 How to Use

### 1. **Configure API Key**
- Enter your Gemini API key in the sidebar
- Click "Configure" to activate AI features

### 2. **Upload Content**
- **PDF Files**: Upload PDF documents to extract text content
- **YouTube Videos**: Paste YouTube URLs to process video transcripts

### 3. **Generate Blogs**
- Enter your blog request in the text area
- Click "Generate Blog" to create content
- View and download your generated blogs

### 4. **Manage Knowledge Base**
- Search through processed documents
- Clear content when needed
- Track document count in the sidebar

## 📁 Project Structure

```
blog-assistant/
├── complete_app.py          # Main Streamlit application
├── simple_app.py           # Basic version for testing
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
├── .gitignore             # Git ignore file
├── LICENSE                # MIT License
└── utils/                 # Utility modules
    ├── __init__.py
    ├── pdf_parser.py      # PDF text extraction
    ├── youtube_transcriber.py  # YouTube transcript processing
    ├── vector_store.py    # ChromaDB integration
    └── blog_generator.py  # Gemini AI integration
```

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

### Streamlit Configuration
The app uses default Streamlit settings. You can customize by creating `.streamlit/config.toml`:
```toml
[server]
port = 8501
address = "localhost"

[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
```

## 🎨 Features in Detail

### PDF Processing
- Extracts text from all pages
- Handles various PDF formats
- Cleans and formats extracted text
- Stores content in knowledge base

### YouTube Integration
- Supports multiple YouTube URL formats
- Extracts video transcripts
- Processes video metadata
- Fallback methods for unavailable transcripts

### AI Blog Generation
- Uses Google Gemini 2.5 Flash model
- Context-aware content generation
- Multiple writing styles
- Professional formatting

### Knowledge Management
- Persistent storage with ChromaDB
- Vector-based search capabilities
- Document metadata tracking
- Easy content retrieval

## 🚀 Deployment

### Local Deployment
```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run complete_app.py
```

### Streamlit Cloud Deployment
1. Push your code to GitHub
2. Connect your repository to [Streamlit Cloud](https://streamlit.io/cloud)
3. Deploy with one click

### Docker Deployment
```bash
# Build the image
docker build -t blog-assistant .

# Run the container
docker run -p 8501:8501 blog-assistant
```

## 📊 API Usage

### Google Gemini API
- **Model**: gemini-1.5-flash
- **Rate Limit**: 15 requests per minute (free tier)
- **Cost**: Free for basic usage

### Rate Limits
- PDF processing: No limits
- YouTube processing: No limits
- Blog generation: 15 requests/minute (Gemini API limit)

## 🔒 Security

- API keys are stored securely in session state
- No sensitive data is logged or stored permanently
- All processing happens locally
- HTTPS recommended for production

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Google Gemini AI](https://ai.google.dev/) for the AI capabilities
- [Streamlit](https://streamlit.io/) for the web framework
- [ChromaDB](https://www.trychroma.com/) for vector storage
- [PyPDF2](https://pypdf2.readthedocs.io/) for PDF processing

## 📞 Support

- **Email**: chandiransrm@gmail.com
- **GitHub Issues**: [Create an issue](https://github.com/your-username/blog-assistant/issues)
- **Documentation**: [Wiki](https://github.com/your-username/blog-assistant/wiki)

## 🔄 Version History

- **v1.0.0** - Initial release with basic blog generation
- **v1.1.0** - Added PDF processing capabilities
- **v1.2.0** - Integrated YouTube transcript processing
- **v1.3.0** - Enhanced UI and knowledge base management

---

**Made with ❤️ by [Your Name]**

⭐ **Star this repository if you find it helpful!**
