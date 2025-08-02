#!/usr/bin/env python3
"""
Test script to verify StudyMate setup and dependencies
"""

import sys
import os

def test_imports():
    """Test if all required packages can be imported"""
    print("🔍 Testing package imports...")
    
    try:
        import streamlit
        print("✅ Streamlit imported successfully")
    except ImportError as e:
        print(f"❌ Streamlit import failed: {e}")
        return False
    
    try:
        import fitz
        print("✅ PyMuPDF (fitz) imported successfully")
    except ImportError as e:
        print(f"❌ PyMuPDF import failed: {e}")
        return False
    
    try:
        import faiss
        print("✅ FAISS imported successfully")
    except ImportError as e:
        print(f"❌ FAISS import failed: {e}")
        return False
    
    try:
        from sentence_transformers import SentenceTransformer
        print("✅ Sentence Transformers imported successfully")
    except ImportError as e:
        print(f"❌ Sentence Transformers import failed: {e}")
        return False
    
    try:
        from transformers import pipeline
        print("✅ Transformers imported successfully")
    except ImportError as e:
        print(f"❌ Transformers import failed: {e}")
        return False
    
    try:
        from ibm_watson import SpeechToTextV1, NaturalLanguageUnderstandingV1
        print("✅ IBM Watson imported successfully")
    except ImportError as e:
        print(f"❌ IBM Watson import failed: {e}")
        return False
    
    return True

def test_custom_modules():
    """Test if custom modules can be imported"""
    print("\n🔍 Testing custom modules...")
    
    try:
        from utils.pdf_processor import PDFProcessor
        print("✅ PDF Processor imported successfully")
    except ImportError as e:
        print(f"❌ PDF Processor import failed: {e}")
        return False
    
    try:
        from utils.vector_store import VectorStore
        print("✅ Vector Store imported successfully")
    except ImportError as e:
        print(f"❌ Vector Store import failed: {e}")
        return False
    
    try:
        from utils.ai_qa import AIQA
        print("✅ AI QA imported successfully")
    except ImportError as e:
        print(f"❌ AI QA import failed: {e}")
        return False
    
    try:
        from utils.ibm_services import IBMServices
        print("✅ IBM Services imported successfully")
    except ImportError as e:
        print(f"❌ IBM Services import failed: {e}")
        return False
    
    try:
        from utils.bookmark_manager import BookmarkManager
        print("✅ Bookmark Manager imported successfully")
    except ImportError as e:
        print(f"❌ Bookmark Manager import failed: {e}")
        return False
    
    return True

def test_initialization():
    """Test if components can be initialized"""
    print("\n🔍 Testing component initialization...")
    
    try:
        from utils.pdf_processor import PDFProcessor
        processor = PDFProcessor()
        print("✅ PDF Processor initialized successfully")
    except Exception as e:
        print(f"❌ PDF Processor initialization failed: {e}")
        return False
    
    try:
        from utils.vector_store import VectorStore
        vector_store = VectorStore()
        print("✅ Vector Store initialized successfully")
    except Exception as e:
        print(f"❌ Vector Store initialization failed: {e}")
        return False
    
    try:
        from utils.ai_qa import AIQA
        ai_qa = AIQA()
        print("✅ AI QA initialized successfully")
    except Exception as e:
        print(f"❌ AI QA initialization failed: {e}")
        return False
    
    try:
        from utils.ibm_services import IBMServices
        ibm_services = IBMServices()
        print("✅ IBM Services initialized successfully")
    except Exception as e:
        print(f"❌ IBM Services initialization failed: {e}")
        return False
    
    try:
        from utils.bookmark_manager import BookmarkManager
        bookmark_manager = BookmarkManager()
        print("✅ Bookmark Manager initialized successfully")
    except Exception as e:
        print(f"❌ Bookmark Manager initialization failed: {e}")
        return False
    
    return True

def test_environment():
    """Test environment variables"""
    print("\n🔍 Testing environment variables...")
    
    # Check if .env file exists
    if os.path.exists('.env'):
        print("✅ .env file found")
    else:
        print("⚠️  .env file not found (create one from env_example.txt)")
    
    # Check IBM Watson credentials
    ibm_watson_key = os.getenv('IBM_WATSON_API_KEY')
    ibm_translator_key = os.getenv('IBM_TRANSLATOR_API_KEY')
    
    if ibm_watson_key:
        print("✅ IBM Watson API key found")
    else:
        print("⚠️  IBM Watson API key not found")
    
    if ibm_translator_key:
        print("✅ IBM Translator API key found")
    else:
        print("⚠️  IBM Translator API key not found")
    
    return True

def main():
    """Run all tests"""
    print("🚀 StudyMate Setup Test")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("\n❌ Package import tests failed. Please install missing dependencies.")
        sys.exit(1)
    
    # Test custom modules
    if not test_custom_modules():
        print("\n❌ Custom module tests failed. Please check the utils directory.")
        sys.exit(1)
    
    # Test initialization
    if not test_initialization():
        print("\n❌ Component initialization tests failed.")
        sys.exit(1)
    
    # Test environment
    test_environment()
    
    print("\n" + "=" * 50)
    print("✅ All tests passed! StudyMate is ready to run.")
    print("\nTo start the application, run:")
    print("streamlit run app.py")
    
    print("\n📝 Next steps:")
    print("1. Set up your IBM Watson API credentials in .env file")
    print("2. Run 'streamlit run app.py' to start the application")
    print("3. Open http://localhost:8501 in your browser")

if __name__ == "__main__":
    main() 