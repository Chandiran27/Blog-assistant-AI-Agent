import os
from typing import Dict, Any

class Config:
    """Application configuration"""
    
    # API Keys
    GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY', '')
    
    # Model Configuration
    GEMINI_MODEL = os.getenv('GEMINI_MODEL', 'gemini-1.5-flash')
    MAX_TOKENS = int(os.getenv('MAX_TOKENS', '2000'))
    
    # Vector Store Configuration
    CHROMA_PERSIST_DIR = os.getenv('CHROMA_PERSIST_DIR', './chroma_db')
    CHUNK_SIZE = int(os.getenv('CHUNK_SIZE', '1000'))
    CHUNK_OVERLAP = int(os.getenv('CHUNK_OVERLAP', '200'))
    
    # Streamlit Configuration
    STREAMLIT_SERVER_PORT = int(os.getenv('STREAMLIT_SERVER_PORT', '8501'))
    STREAMLIT_SERVER_ADDRESS = os.getenv('STREAMLIT_SERVER_ADDRESS', '0.0.0.0')
    
    # File Upload Configuration
    MAX_FILE_SIZE = int(os.getenv('MAX_FILE_SIZE', '50'))  # MB
    ALLOWED_FILE_TYPES = ['pdf']
    
    # YouTube Configuration
    YOUTUBE_MAX_DURATION = int(os.getenv('YOUTUBE_MAX_DURATION', '3600'))  # seconds (1 hour)
    
    # Blog Generation Configuration
    DEFAULT_BLOG_STYLE = os.getenv('DEFAULT_BLOG_STYLE', 'default')
    AVAILABLE_STYLES = ['default', 'technical', 'casual', 'academic']
    
    @classmethod
    def validate_config(cls) -> Dict[str, Any]:
        """Validate configuration and return any issues"""
        issues = []
        
        if not cls.GOOGLE_API_KEY:
            issues.append("GOOGLE_API_KEY is not set")
        
        if cls.MAX_TOKENS <= 0:
            issues.append("MAX_TOKENS must be positive")
        
        if cls.CHUNK_SIZE <= 0:
            issues.append("CHUNK_SIZE must be positive")
        
        if cls.CHUNK_OVERLAP < 0:
            issues.append("CHUNK_OVERLAP must be non-negative")
        
        if cls.CHUNK_OVERLAP >= cls.CHUNK_SIZE:
            issues.append("CHUNK_OVERLAP must be less than CHUNK_SIZE")
        
        return {
            'valid': len(issues) == 0,
            'issues': issues
        }
    
    @classmethod
    def get_streamlit_config(cls) -> Dict[str, Any]:
        """Get Streamlit-specific configuration"""
        return {
            'server.port': cls.STREAMLIT_SERVER_PORT,
            'server.address': cls.STREAMLIT_SERVER_ADDRESS,
            'server.headless': True,
            'server.enableCORS': False,
            'server.enableXsrfProtection': False,
            'browser.gatherUsageStats': False
        }
