#!/usr/bin/env python3
"""
Example usage of AI Blog Assistant
This script demonstrates how to use the components programmatically
"""

import os
import sys
from datetime import datetime

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def example_pdf_processing():
    """Example of PDF processing"""
    print("📄 Example: PDF Processing")
    print("-" * 30)
    
    from utils.pdf_parser import PDFParser
    
    # Initialize PDF parser
    parser = PDFParser()
    
    # Example: Parse a PDF file
    # pdf_path = "example.pdf"
    # try:
    #     content = parser.parse_pdf(pdf_path)
    #     print(f"✅ Extracted {len(content)} characters from PDF")
    #     return content
    # except Exception as e:
    #     print(f"❌ Error parsing PDF: {e}")
    #     return None
    
    print("📝 Note: Add a PDF file to test this functionality")
    return "Sample PDF content for demonstration purposes."

def example_youtube_processing():
    """Example of YouTube processing"""
    print("\n🎥 Example: YouTube Processing")
    print("-" * 30)
    
    from utils.youtube_transcriber import YouTubeTranscriber
    
    # Initialize YouTube transcriber
    transcriber = YouTubeTranscriber()
    
    # Example: Get transcript from YouTube video
    # youtube_url = "https://www.youtube.com/watch?v=example"
    # try:
    #     transcript = transcriber.get_transcript(youtube_url)
    #     print(f"✅ Extracted {len(transcript)} characters from YouTube video")
    #     return transcript
    # except Exception as e:
    #     print(f"❌ Error getting transcript: {e}")
    #     return None
    
    print("📝 Note: Add a YouTube URL to test this functionality")
    return "Sample YouTube transcript content for demonstration purposes."

def example_vector_store():
    """Example of vector store operations"""
    print("\n🧠 Example: Vector Store Operations")
    print("-" * 30)
    
    from utils.vector_store import VectorStore
    
    # Initialize vector store
    store = VectorStore(persist_directory="./example_chroma_db")
    
    # Add documents to the knowledge base
    documents = [
        {
            'content': "Artificial Intelligence is transforming the way we work and live.",
            'metadata': {'source': 'ai_article.pdf', 'type': 'pdf', 'topic': 'AI'}
        },
        {
            'content': "Machine learning algorithms can process vast amounts of data efficiently.",
            'metadata': {'source': 'ml_video.mp4', 'type': 'youtube', 'topic': 'ML'}
        },
        {
            'content': "Deep learning has revolutionized computer vision and natural language processing.",
            'metadata': {'source': 'dl_research.pdf', 'type': 'pdf', 'topic': 'Deep Learning'}
        }
    ]
    
    for doc in documents:
        result = store.add_document(doc['content'], doc['metadata'])
        print(f"✅ Added document: {doc['metadata']['source']}")
    
    # Search the knowledge base
    query = "artificial intelligence and machine learning"
    results = store.search(query, top_k=3)
    
    print(f"\n🔍 Search results for: '{query}'")
    for i, result in enumerate(results, 1):
        print(f"{i}. Source: {result['metadata']['source']}")
        print(f"   Content: {result['content'][:100]}...")
    
    # Get statistics
    stats = store.get_collection_stats()
    print(f"\n📊 Knowledge Base Statistics:")
    print(f"   Documents: {stats['document_count']}")
    print(f"   Total Chunks: {stats['total_chunks']}")
    
    return results

def example_blog_generation():
    """Example of blog generation"""
    print("\n🤖 Example: Blog Generation")
    print("-" * 30)
    
    # Check if API key is available
    if not os.getenv('GOOGLE_API_KEY'):
        print("⚠️ GOOGLE_API_KEY not set. Skipping blog generation example.")
        print("   Set your API key: export GOOGLE_API_KEY=your_key_here")
        return None
    
    from utils.blog_generator import BlogGenerator
    
    # Initialize blog generator
    generator = BlogGenerator()
    
    # Example context (from vector store search)
    context = [
        {
            'content': 'Artificial Intelligence is transforming the way we work and live.',
            'metadata': {'source': 'ai_article.pdf'}
        },
        {
            'content': 'Machine learning algorithms can process vast amounts of data efficiently.',
            'metadata': {'source': 'ml_video.mp4'}
        }
    ]
    
    # Generate blog with different styles
    styles = ['default', 'technical', 'casual', 'academic']
    
    for style in styles:
        try:
            print(f"\n📝 Generating {style} style blog...")
            blog = generator.generate_blog(
                prompt="Write about the impact of AI on modern society",
                context=context,
                style=style
            )
            print(f"✅ Generated {style} blog ({len(blog)} characters)")
            print(f"Preview: {blog[:200]}...")
        except Exception as e:
            print(f"❌ Error generating {style} blog: {e}")
    
    return "Blog generation examples completed."

def example_complete_workflow():
    """Example of complete workflow"""
    print("\n🔄 Example: Complete Workflow")
    print("-" * 30)
    
    # 1. Process documents (simulated)
    pdf_content = example_pdf_processing()
    youtube_content = example_youtube_processing()
    
    # 2. Store in vector database
    store = VectorStore(persist_directory="./workflow_chroma_db")
    
    # Add documents
    store.add_document(pdf_content, {
        'source': 'example.pdf',
        'type': 'pdf',
        'uploaded_at': datetime.now().isoformat()
    })
    
    store.add_document(youtube_content, {
        'source': 'example_video.mp4',
        'type': 'youtube',
        'uploaded_at': datetime.now().isoformat()
    })
    
    # 3. Search for relevant content
    query = "technology trends"
    results = store.search(query, top_k=2)
    
    # 4. Generate blog (if API key available)
    if os.getenv('GOOGLE_API_KEY'):
        generator = BlogGenerator()
        blog = generator.generate_blog(
            prompt="Write about emerging technology trends",
            context=results,
            style='default'
        )
        print(f"✅ Generated blog: {len(blog)} characters")
    else:
        print("⚠️ Skipping blog generation (no API key)")
    
    print("✅ Complete workflow example finished!")

def main():
    """Run all examples"""
    print("🚀 AI Blog Assistant - Example Usage")
    print("=" * 50)
    
    # Run individual examples
    example_pdf_processing()
    example_youtube_processing()
    example_vector_store()
    example_blog_generation()
    
    # Run complete workflow
    example_complete_workflow()
    
    print("\n" + "=" * 50)
    print("🎉 All examples completed!")
    print("\n📋 To run the full application:")
    print("1. Set your GOOGLE_API_KEY")
    print("2. Run: streamlit run app.py")
    print("3. Open your browser to http://localhost:8501")

if __name__ == "__main__":
    main()
