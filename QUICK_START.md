# 🚀 Quick Start Guide - AI Blog Assistant

## 📍 Project Location
```
C:\Users\ASUS\Cursor\Blog assistant
```

## ⚡ Quick Commands

### 🚀 EASIEST WAY - Double Click Batch Files!

**For Complete App (Recommended):**
- Double-click `start_app.bat`
- App opens automatically at: http://localhost:8505

**For Simple App (Basic):**
- Double-click `start_simple_app.bat`
- App opens automatically at: http://localhost:8504

### 📝 Manual Commands (Alternative)

**Start Complete App:**
```bash
cd "C:\Users\ASUS\Cursor\Blog assistant"
streamlit run complete_app.py --server.address localhost --server.port 8505
```
**Access:** http://localhost:8505

**Start Simple App:**
```bash
cd "C:\Users\ASUS\Cursor\Blog assistant"
streamlit run simple_app.py --server.address localhost --server.port 8504
```
**Access:** http://localhost:8504

## 🔧 Troubleshooting

### If dependencies are missing:
```bash
pip install -r requirements.txt
```

### If port is busy, try different port:
```bash
streamlit run complete_app.py --server.address localhost --server.port 8506
```

### Data Management Commands:
```bash
# View all stored data
python manage_data.py view

# Create backup of all data
python manage_data.py backup

# Clear all stored data
python manage_data.py clear

# Restore from backup
python manage_data.py restore --backup-path backup_20241201_143022
```

## 📋 What You Need

1. **Python** (already installed)
2. **Your Gemini API Key** (enter in the app sidebar)
3. **PDF files** (optional - for processing)
4. **YouTube URLs** (optional - for transcripts)

## 🎯 Features Available

- ✅ PDF text extraction
- ✅ YouTube transcript processing
- ✅ AI blog generation
- ✅ Knowledge base management
- ✅ Download generated blogs
- ✅ Interactive chat interface
- ✅ **Persistent storage** - All data saved automatically
- ✅ **Data management** - Backup, restore, and clear data

## 📞 Support

- **Email:** chandiransrm@gmail.com
- **GitHub:** [Your Repository Link]

---
**Made with ❤️ for easy hosting anytime!**
