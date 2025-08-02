#!/usr/bin/env python3
"""
Demo script showing how to use StudyMate components programmatically
"""

import os
import tempfile
from utils.pdf_processor import PDFProcessor
from utils.vector_store import VectorStore
from utils.ai_qa import AIQA
from utils.ibm_services import IBMServices
from utils.bookmark_manager import BookmarkManager

def create_sample_pdf():
    """Create a sample PDF for demonstration"""
    try:
        import fitz
        
        # Create a simple PDF with some academic content
        doc = fitz.open()
        page = doc.new_page()
        
        # Add some sample text
        text = """
        Introduction to Machine Learning
        
        Machine learning is a subset of artificial intelligence that enables computers to learn and make decisions without being explicitly programmed. It focuses on developing algorithms that can access data and use it to learn for themselves.
        
        Key Concepts:
        1. Supervised Learning: Learning from labeled training data
        2. Unsupervised Learning: Finding patterns in unlabeled data
        3. Reinforcement Learning: Learning through interaction with environment
        
        Applications:
        - Image recognition
        - Natural language processing
        - Recommendation systems
        - Autonomous vehicles
        
        The field continues to evolve rapidly with new techniques and applications being developed regularly.
        """
        
        page.insert_text((50, 50), text, fontsize=12)
        
        # Save to current directory with a simpler approach
        pdf_path = os.path.join(os.getcwd(), "sample_ml_document.pdf")
        doc.save(pdf_path)
        doc.close()
        
        return pdf_path
    except ImportError:
        print("PyMuPDF not available for creating sample PDF")
        return None

def demo_pdf_processing():
    """Demonstrate PDF processing"""
    print("📄 PDF Processing Demo")
    print("-" * 30)
    
    pdf_processor = PDFProcessor()
    
    # Create sample PDF
    pdf_path = create_sample_pdf()
    if not pdf_path:
        print("❌ Could not create sample PDF")
        return []
    
    try:
        # Read the PDF file
        with open(pdf_path, 'rb') as f:
            chunks = pdf_processor.extract_text_from_pdf(f, "sample_ml_notes.pdf")
        
        print(f"✅ Extracted {len(chunks)} text chunks from PDF")
        print(f"📄 Sample chunk: {chunks[0]['text'][:100]}...")
        
        # Clean up
        os.unlink(pdf_path)
        
        return chunks
    except Exception as e:
        print(f"❌ PDF processing failed: {e}")
        return []

def demo_vector_search(chunks):
    """Demonstrate vector search"""
    print("\n🔍 Vector Search Demo")
    print("-" * 30)
    
    if not chunks:
        print("❌ No chunks available for vector search")
        return
    
    vector_store = VectorStore()
    vector_store.add_documents(chunks)
    
    # Test search
    query = "What is machine learning?"
    results = vector_store.search(query, top_k=2)
    
    print(f"✅ Found {len(results)} relevant results for: '{query}'")
    for i, result in enumerate(results, 1):
        print(f"  {i}. Score: {result['score']:.3f}")
        print(f"     Text: {result['text'][:100]}...")
        print(f"     Source: {result['filename']}, Page {result['page']}")

def demo_ai_qa(chunks):
    """Demonstrate AI Q&A"""
    print("\n🤖 AI Q&A Demo")
    print("-" * 30)
    
    if not chunks:
        print("❌ No chunks available for Q&A")
        return
    
    ai_qa = AIQA()
    
    # Test questions
    questions = [
        "What is machine learning?",
        "What are the main types of machine learning?",
        "What are some applications of machine learning?"
    ]
    
    for question in questions:
        print(f"\n❓ Question: {question}")
        answer = ai_qa.generate_answer(question, chunks[:2])  # Use first 2 chunks
        print(f"💡 Answer: {answer}")

def demo_bookmark_manager():
    """Demonstrate bookmark management"""
    print("\n🔖 Bookmark Manager Demo")
    print("-" * 30)
    
    bookmark_manager = BookmarkManager("demo_bookmarks.json")
    
    # Add some sample bookmarks
    sample_bookmarks = [
        {
            "question": "What is machine learning?",
            "answer": "Machine learning is a subset of AI that enables computers to learn from data.",
            "sources": [{"filename": "ml_notes.pdf", "page": 1, "score": 0.95}]
        },
        {
            "question": "What are supervised learning applications?",
            "answer": "Supervised learning is used in image recognition and recommendation systems.",
            "sources": [{"filename": "ml_notes.pdf", "page": 2, "score": 0.88}]
        }
    ]
    
    for bookmark in sample_bookmarks:
        success = bookmark_manager.add_bookmark(
            bookmark["question"],
            bookmark["answer"],
            bookmark["sources"]
        )
        if success:
            print(f"✅ Added bookmark: {bookmark['question'][:50]}...")
    
    # Retrieve bookmarks
    all_bookmarks = bookmark_manager.get_bookmarks()
    print(f"\n📚 Total bookmarks: {len(all_bookmarks)}")
    
    # Search bookmarks
    search_results = bookmark_manager.search_bookmarks("machine learning")
    print(f"🔍 Found {len(search_results)} bookmarks containing 'machine learning'")
    
    # Clean up
    if os.path.exists("demo_bookmarks.json"):
        os.unlink("demo_bookmarks.json")

def demo_ibm_services():
    """Demonstrate IBM services (if available)"""
    print("\n🌐 IBM Services Demo")
    print("-" * 30)
    
    ibm_services = IBMServices()
    
    # Check service availability
    stt_available = ibm_services.is_service_available('speech_to_text')
    translator_available = ibm_services.is_service_available('language_translator')
    
    print(f"🎤 Speech-to-Text: {'✅ Available' if stt_available else '❌ Not configured'}")
    print(f"🌐 Language Translator: {'✅ Available' if translator_available else '❌ Not configured'}")
    
    if translator_available:
        # Test translation
        test_text = "Hello, how are you?"
        translated = ibm_services.translate_text(test_text, target_language='es')
        if translated:
            print(f"🌐 Translation test: '{test_text}' → '{translated}'")
    
    # Get supported languages
    languages = ibm_services.get_supported_languages()
    if languages:
        print(f"🌍 Supported languages: {len(languages)} languages available")

def main():
    """Run all demos"""
    print("🚀 StudyMate Component Demo")
    print("=" * 50)
    
    # Demo PDF processing
    chunks = demo_pdf_processing()
    
    # Demo vector search
    demo_vector_search(chunks)
    
    # Demo AI Q&A
    demo_ai_qa(chunks)
    
    # Demo bookmark manager
    demo_bookmark_manager()
    
    # Demo IBM services
    demo_ibm_services()
    
    print("\n" + "=" * 50)
    print("✅ Demo completed successfully!")
    print("\n📝 To run the full application:")
    print("streamlit run app.py")

if __name__ == "__main__":
    main() 