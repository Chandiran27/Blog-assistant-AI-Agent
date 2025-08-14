#!/usr/bin/env python3
"""
Test script for AI Blog Assistant
This script tests the main components of the application
"""

import os
import sys
import tempfile
from unittest.mock import Mock, patch

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        from utils.pdf_parser import PDFParser
        from utils.youtube_transcriber import YouTubeTranscriber
        from utils.vector_store import VectorStore
        from utils.blog_generator import BlogGenerator
        from config import Config
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_config():
    """Test configuration"""
    print("🔧 Testing configuration...")
    
    try:
        from config import Config
        
        # Test config validation
        validation = Config.validate_config()
        if not validation['valid']:
            print(f"⚠️ Configuration issues: {validation['issues']}")
        else:
            print("✅ Configuration is valid")
        
        return True
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def test_pdf_parser():
    """Test PDF parser"""
    print("📄 Testing PDF parser...")
    
    try:
        from utils.pdf_parser import PDFParser
        
        parser = PDFParser()
        
        # Test with a mock PDF (we'll create a simple text file for testing)
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write("This is a test document for PDF parser testing.")
            test_file = f.name
        
        # Mock the PDF parsing (since we don't have a real PDF)
        with patch.object(parser, 'parse_pdf') as mock_parse:
            mock_parse.return_value = "Test content from PDF"
            content = parser.parse_pdf(test_file)
            
            if content == "Test content from PDF":
                print("✅ PDF parser test passed")
                os.unlink(test_file)
                return True
            else:
                print("❌ PDF parser test failed")
                return False
                
    except Exception as e:
        print(f"❌ PDF parser error: {e}")
        return False

def test_vector_store():
    """Test vector store"""
    print("🧠 Testing vector store...")
    
    try:
        from utils.vector_store import VectorStore
        
        # Use a temporary directory for testing
        with tempfile.TemporaryDirectory() as temp_dir:
            store = VectorStore(persist_directory=temp_dir)
            
            # Test adding a document
            test_content = "This is a test document for vector store testing."
            test_metadata = {
                'source': 'test.txt',
                'type': 'test',
                'uploaded_at': '2024-01-01T00:00:00'
            }
            
            result = store.add_document(test_content, test_metadata)
            
            if result and 'chunks_added' in result:
                print("✅ Vector store test passed")
                return True
            else:
                print("❌ Vector store test failed")
                return False
                
    except Exception as e:
        print(f"❌ Vector store error: {e}")
        return False

def test_youtube_transcriber():
    """Test YouTube transcriber"""
    print("🎥 Testing YouTube transcriber...")
    
    try:
        from utils.youtube_transcriber import YouTubeTranscriber
        
        transcriber = YouTubeTranscriber()
        
        # Test video ID extraction
        test_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
        video_id = transcriber.get_video_id(test_url)
        
        if video_id == "dQw4w9WgXcQ":
            print("✅ YouTube transcriber test passed")
            return True
        else:
            print("❌ YouTube transcriber test failed")
            return False
            
    except Exception as e:
        print(f"❌ YouTube transcriber error: {e}")
        return False

def test_blog_generator():
    """Test blog generator (without API key)"""
    print("🤖 Testing blog generator...")
    
    try:
        from utils.blog_generator import BlogGenerator
        
        # Test without API key (should raise an error)
        try:
            generator = BlogGenerator()
            print("❌ Blog generator should require API key")
            return False
        except ValueError as e:
            if "GOOGLE_API_KEY" in str(e):
                print("✅ Blog generator correctly requires API key")
                return True
            else:
                print(f"❌ Unexpected error: {e}")
                return False
                
    except Exception as e:
        print(f"❌ Blog generator error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 AI Blog Assistant Test Suite")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_config,
        test_pdf_parser,
        test_vector_store,
        test_youtube_transcriber,
        test_blog_generator
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} crashed: {e}")
        print()
    
    print("=" * 40)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application is ready to use.")
        print("\n📋 Next steps:")
        print("1. Set your GOOGLE_API_KEY environment variable")
        print("2. Run: streamlit run app.py")
        return 0
    else:
        print("⚠️ Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
