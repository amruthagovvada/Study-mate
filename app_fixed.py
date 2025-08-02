import streamlit as st
import os
import tempfile
from datetime import datetime
from typing import List, Dict
import io

# Page configuration
st.set_page_config(
    page_title="StudyMate - AI Academic Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #6C63FF 0%, #8B7CF6 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .feature-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    
    .answer-box {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #6C63FF;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state with lazy loading
if 'components_loaded' not in st.session_state:
    st.session_state.components_loaded = False

if 'uploaded_files' not in st.session_state:
    st.session_state.uploaded_files = []

if 'current_question' not in st.session_state:
    st.session_state.current_question = ""

if 'current_answer' not in st.session_state:
    st.session_state.current_answer = None

def load_components():
    """Lazy load components only when needed"""
    if st.session_state.components_loaded:
        return True
    
    try:
        # Import here to avoid initial loading issues
        from utils.pdf_processor import PDFProcessor
        from utils.vector_store import VectorStore
        from utils.ai_qa import AIQA
        from utils.ibm_services import IBMServices
        from utils.bookmark_manager import BookmarkManager
        
        with st.spinner("🔄 Loading StudyMate components..."):
            # Initialize components
            if 'pdf_processor' not in st.session_state:
                st.session_state.pdf_processor = PDFProcessor()
                
            if 'bookmark_manager' not in st.session_state:
                st.session_state.bookmark_manager = BookmarkManager()
                
            if 'ibm_services' not in st.session_state:
                st.session_state.ibm_services = IBMServices()
            
            # These are more resource intensive, so load them last
            if 'vector_store' not in st.session_state:
                try:
                    st.session_state.vector_store = VectorStore()
                    st.success("✅ Vector store loaded successfully")
                except Exception as e:
                    st.warning(f"⚠️ Vector store using fallback mode: {str(e)}")
                    st.session_state.vector_store = None
                    
            if 'ai_qa' not in st.session_state:
                try:
                    st.session_state.ai_qa = AIQA()
                    st.success("✅ AI QA system loaded successfully")
                except Exception as e:
                    st.warning(f"⚠️ AI QA system using fallback mode: {str(e)}")
                    st.session_state.ai_qa = None
        
        st.session_state.components_loaded = True
        return True
        
    except Exception as e:
        st.error(f"❌ Failed to load components: {str(e)}")
        return False

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>📚 StudyMate</h1>
        <p>Your AI-powered academic assistant for intelligent PDF analysis and Q&A</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Show loading button for components
    if not st.session_state.components_loaded:
        st.info("📦 StudyMate components are ready to load. Click below to initialize:")
        if st.button("🚀 Initialize StudyMate", type="primary"):
            if load_components():
                st.rerun()
        
        # Show basic info while not loaded
        st.markdown("""
        ### 🌟 Welcome to StudyMate!
        
        **Features:**
        - 📄 PDF Upload and Analysis
        - 🔍 AI-Powered Question Answering  
        - 🔖 Bookmark Management
        - 🌐 Multi-language Support
        - 🎤 Voice Input (Optional)
        
        Click "Initialize StudyMate" above to start using the full application.
        """)
        return
    
    # Main interface (only shown after components are loaded)
    show_main_interface()

def show_main_interface():
    """Show the main StudyMate interface"""
    
    # Sidebar
    with st.sidebar:
        st.header("🎯 Quick Actions")
        
        # File upload
        st.subheader("📄 Upload PDFs")
        uploaded_files = st.file_uploader(
            "Choose PDF files",
            type=['pdf'],
            accept_multiple_files=True,
            help="Upload multiple PDF files for analysis"
        )
        
        if uploaded_files:
            process_uploaded_files(uploaded_files)
        
        # Show uploaded files
        if st.session_state.uploaded_files:
            st.subheader("📚 Uploaded Documents")
            for file_info in st.session_state.uploaded_files:
                st.write(f"📄 {file_info['name']} ({file_info.get('pages', 'N/A')} pages)")
        
        # Component status
        st.subheader("🔧 System Status")
        st.write(f"📄 PDF Processor: {'✅' if st.session_state.get('pdf_processor') else '❌'}")
        st.write(f"🔍 Vector Store: {'✅' if st.session_state.get('vector_store') else '❌'}")
        st.write(f"🤖 AI QA: {'✅' if st.session_state.get('ai_qa') else '❌'}")
        st.write(f"🔖 Bookmarks: {'✅' if st.session_state.get('bookmark_manager') else '❌'}")
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("🤖 Ask Questions")
        
        # Question input
        question = st.text_area(
            "Enter your question:",
            placeholder="Ask anything about your uploaded documents...",
            height=100
        )
        
        if st.button("🔍 Search", type="primary"):
            if question.strip():
                process_question(question)
        
        # Display answer
        if st.session_state.current_answer:
            display_answer(st.session_state.current_answer)
    
    with col2:
        st.header("📊 Statistics")
        
        # Document stats
        total_docs = len(st.session_state.uploaded_files)
        st.metric("📄 Documents", total_docs)
        
        if st.session_state.get('vector_store'):
            total_chunks = st.session_state.vector_store.get_total_documents()
            st.metric("🔍 Text Chunks", total_chunks)

def process_uploaded_files(uploaded_files):
    """Process uploaded PDF files"""
    if not st.session_state.get('pdf_processor') or not st.session_state.get('vector_store'):
        st.error("Components not loaded yet. Please initialize StudyMate first.")
        return
    
    with st.spinner("Processing PDF files..."):
        for uploaded_file in uploaded_files:
            # Check if file already processed
            if not any(f['name'] == uploaded_file.name for f in st.session_state.uploaded_files):
                try:
                    # Process PDF
                    chunks = st.session_state.pdf_processor.extract_text_from_pdf(
                        uploaded_file, uploaded_file.name
                    )
                    
                    if chunks:
                        # Add to vector store
                        if st.session_state.vector_store:
                            st.session_state.vector_store.add_documents(chunks)
                        
                        # Add to uploaded files list
                        st.session_state.uploaded_files.append({
                            'name': uploaded_file.name,
                            'pages': max(chunk['page'] for chunk in chunks) if chunks else 0,
                            'chunks': len(chunks)
                        })
                        
                        st.success(f"✅ Processed {uploaded_file.name} ({len(chunks)} chunks)")
                    else:
                        st.error(f"❌ Failed to process {uploaded_file.name}")
                        
                except Exception as e:
                    st.error(f"❌ Error processing {uploaded_file.name}: {str(e)}")

def process_question(question: str):
    """Process user question and generate answer"""
    if not st.session_state.get('vector_store'):
        st.error("Vector store not available. Cannot search documents.")
        return
    
    with st.spinner("Analyzing your question..."):
        try:
            # Search for relevant chunks
            relevant_chunks = st.session_state.vector_store.search(question, top_k=3)
            
            if not relevant_chunks:
                st.warning("No relevant information found in your documents. Please upload some PDFs first.")
                return
            
            # Generate answer
            if st.session_state.get('ai_qa'):
                answer = st.session_state.ai_qa.generate_answer(question, relevant_chunks)
                formatted_answer = st.session_state.ai_qa.format_answer_with_sources(answer, relevant_chunks)
            else:
                # Fallback answer
                answer = f"Based on your documents: {relevant_chunks[0]['text'][:200]}..."
                formatted_answer = {
                    'answer': answer,
                    'sources': [{'filename': chunk['filename'], 'page': chunk['page'], 'score': chunk.get('score', 0)} 
                              for chunk in relevant_chunks]
                }
            
            # Store in session state
            st.session_state.current_question = question
            st.session_state.current_answer = formatted_answer
            
        except Exception as e:
            st.error(f"❌ Error processing question: {str(e)}")

def display_answer(answer_data: Dict):
    """Display the answer with formatting"""
    st.markdown(f"""
    <div class="answer-box">
        <h3>💡 Answer</h3>
        <p>{answer_data['answer']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sources
    if answer_data.get('sources'):
        st.subheader("📚 Sources")
        for source in answer_data['sources']:
            st.write(f"📄 **{source['filename']}** - Page {source['page']}")

if __name__ == "__main__":
    main()
