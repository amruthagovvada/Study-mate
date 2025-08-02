import streamlit as st
import os
import tempfile
from datetime import datetime
import base64
from typing import List, Dict
import io
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize theme in session state
if 'theme_mode' not in st.session_state:
    st.session_state.theme_mode = 'light'  # Default to light mode

def get_theme_css():
    """Get CSS styles based on current theme"""
    if st.session_state.theme_mode == 'dark':
        return """
        <style>
            /* Dark Mode Styles */
            .stApp {
                background-color: #1e1e1e !important;
                color: #ffffff !important;
            }
            
            /* Main content background */
            .main .block-container {
                background-color: #1e1e1e !important;
                color: #ffffff !important;
            }
            
            .main-header {
                background: linear-gradient(90deg, #4a4a4a 0%, #6a6a6a 100%);
                padding: 2rem;
                border-radius: 10px;
                color: white !important;
                text-align: center;
                margin-bottom: 2rem;
            }
            
            .feature-card {
                background: #2d2d2d !important;
                padding: 1.5rem;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(255,255,255,0.1);
                margin-bottom: 1rem;
                border: 1px solid #404040;
                color: white !important;
            }
            
            .answer-box {
                background: #2d2d2d !important;
                padding: 1.5rem;
                border-radius: 10px;
                border-left: 4px solid #6C63FF;
                margin: 1rem 0;
                color: white !important;
            }
            
            .source-info {
                background: #1a237e !important;
                padding: 1rem;
                border-radius: 8px;
                margin-top: 1rem;
                color: white !important;
            }
            
            .bookmark-item {
                background: #2d2d2d !important;
                padding: 1rem;
                border-radius: 8px;
                border: 1px solid #404040;
                margin-bottom: 0.5rem;
                color: white !important;
            }
            
            /* Streamlit components dark mode */
            .stTextArea textarea {
                background-color: #2d2d2d !important;
                color: white !important;
                border: 1px solid #404040 !important;
            }
            
            .stTextInput input {
                background-color: #2d2d2d !important;
                color: white !important;
                border: 1px solid #404040 !important;
            }
            
            .stSelectbox select {
                background-color: #2d2d2d !important;
                color: white !important;
                border: 1px solid #404040 !important;
            }
            
            .stSelectbox > div > div {
                background-color: #2d2d2d !important;
                color: white !important;
            }
            
            .stSidebar {
                background-color: #1a1a1a !important;
            }
            
            .stSidebar .stMarkdown {
                color: white !important;
            }
            
            .stExpander {
                background-color: #2d2d2d !important;
                border: 1px solid #404040 !important;
                color: white !important;
            }
            
            /* Headers and text */
            h1, h2, h3, h4, h5, h6 {
                color: white !important;
            }
            
            p, span, div {
                color: white !important;
            }
            
            .stMarkdown {
                color: white !important;
            }
            
            /* Metrics */
            .metric-container {
                background-color: #2d2d2d !important;
                border: 1px solid #404040 !important;
                color: white !important;
            }
            
            /* Buttons */
            .stButton button {
                background-color: #6C63FF !important;
                color: white !important;
                border: 1px solid #6C63FF !important;
            }
            
            .stButton button:hover {
                background-color: #5A52E5 !important;
                border: 1px solid #5A52E5 !important;
            }
            
            /* Info boxes */
            .stInfo {
                background-color: #2d2d2d !important;
                color: white !important;
                border: 1px solid #404040 !important;
            }
            
            .stSuccess {
                background-color: #1B5E20 !important;
                color: white !important;
            }
            
            .stWarning {
                background-color: #F57C00 !important;
                color: white !important;
            }
            
            .stError {
                background-color: #C62828 !important;
                color: white !important;
            }
        </style>
        """
    else:
        return """
        <style>
            /* Light Mode Styles */
            .stApp {
                background-color: #ffffff !important;
                color: #000000 !important;
            }
            
            /* Main content background */
            .main .block-container {
                background-color: #ffffff !important;
                color: #000000 !important;
            }
            
            .main-header {
                background: linear-gradient(90deg, #6C63FF 0%, #8B7CF6 100%);
                padding: 2rem;
                border-radius: 10px;
                color: white !important;
                text-align: center;
                margin-bottom: 2rem;
            }
            
            .feature-card {
                background: white !important;
                padding: 1.5rem;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                margin-bottom: 1rem;
                border: 1px solid #e0e0e0;
                color: #333 !important;
            }
            
            .answer-box {
                background: #f8f9fa !important;
                padding: 1.5rem;
                border-radius: 10px;
                border-left: 4px solid #6C63FF;
                margin: 1rem 0;
                color: #333 !important;
            }
            
            .source-info {
                background: #e3f2fd !important;
                padding: 1rem;
                border-radius: 8px;
                margin-top: 1rem;
                color: #1565c0 !important;
            }
            
            .bookmark-item {
                background: white !important;
                padding: 1rem;
                border-radius: 8px;
                border: 1px solid #e0e0e0;
                margin-bottom: 0.5rem;
                color: #333 !important;
            }
            
            /* Streamlit components light mode */
            .stTextArea textarea {
                background-color: white !important;
                color: #333 !important;
                border: 1px solid #e0e0e0 !important;
            }
            
            .stTextInput input {
                background-color: white !important;
                color: #333 !important;
                border: 1px solid #e0e0e0 !important;
            }
            
            .stSelectbox select {
                background-color: white !important;
                color: #333 !important;
                border: 1px solid #e0e0e0 !important;
            }
            
            .stSelectbox > div > div {
                background-color: white !important;
                color: #333 !important;
            }
            
            .stSidebar {
                background-color: #f8f9fa !important;
            }
            
            .stSidebar .stMarkdown {
                color: #333 !important;
            }
            
            .stExpander {
                background-color: white !important;
                border: 1px solid #e0e0e0 !important;
                color: #333 !important;
            }
            
            /* Headers and text */
            h1, h2, h3, h4, h5, h6 {
                color: #333 !important;
            }
            
            p, span, div {
                color: #333 !important;
            }
            
            .stMarkdown {
                color: #333 !important;
            }
            
            /* Metrics */
            .metric-container {
                background-color: white !important;
                border: 1px solid #e0e0e0 !important;
                color: #333 !important;
            }
            
            /* Buttons */
            .stButton button {
                background-color: #6C63FF !important;
                color: white !important;
                border: 1px solid #6C63FF !important;
            }
            
            .stButton button:hover {
                background-color: #5A52E5 !important;
                border: 1px solid #5A52E5 !important;
            }
            
            /* Info boxes */
            .stInfo {
                background-color: #e3f2fd !important;
                color: #1565c0 !important;
                border: 1px solid #bbdefb !important;
            }
            
            .stSuccess {
                background-color: #e8f5e8 !important;
                color: #2e7d32 !important;
            }
            
            .stWarning {
                background-color: #fff3e0 !important;
                color: #f57c00 !important;
            }
            
            .stError {
                background-color: #ffebee !important;
                color: #c62828 !important;
            }
        </style>
        """

# Apply current theme CSS
st.markdown(get_theme_css(), unsafe_allow_html=True)

# Import our custom modules
from utils.pdf_processor import PDFProcessor
from utils.vector_store import VectorStore
from utils.ai_qa import AIQA
from utils.ibm_services import IBMServices
from utils.bookmark_manager import BookmarkManager

# Initialize session state with error handling
if 'vector_store' not in st.session_state:
    try:
        st.session_state.vector_store = VectorStore()
    except Exception as e:
        st.error(f"Failed to initialize vector store: {str(e)}")
        st.session_state.vector_store = None

if 'pdf_processor' not in st.session_state:
    try:
        st.session_state.pdf_processor = PDFProcessor()
    except Exception as e:
        st.error(f"Failed to initialize PDF processor: {str(e)}")
        st.session_state.pdf_processor = None

if 'ai_qa' not in st.session_state:
    try:
        st.session_state.ai_qa = AIQA()
    except Exception as e:
        st.warning(f"AI QA system not available: {str(e)}")
        st.session_state.ai_qa = None

if 'ibm_services' not in st.session_state:
    try:
        st.session_state.ibm_services = IBMServices()
    except Exception as e:
        st.warning(f"IBM services not available: {str(e)}")
        st.session_state.ibm_services = None

if 'bookmark_manager' not in st.session_state:
    try:
        st.session_state.bookmark_manager = BookmarkManager()
    except Exception as e:
        st.error(f"Failed to initialize bookmark manager: {str(e)}")
        st.session_state.bookmark_manager = None
if 'uploaded_files' not in st.session_state:
    st.session_state.uploaded_files = []
if 'current_question' not in st.session_state:
    st.session_state.current_question = ""
if 'current_answer' not in st.session_state:
    st.session_state.current_answer = None

def main():
    # Add floating theme toggle indicator
    theme_icon = "🌙" if st.session_state.theme_mode == 'light' else "☀️"
    theme_text = "Switch to Dark" if st.session_state.theme_mode == 'light' else "Switch to Light"
    
    # Header
    st.markdown(f"""
    <div class="main-header">
        <h1>📚 StudyMate</h1>
        <p>Your AI-powered academic assistant for intelligent PDF analysis and Q&A</p>
        <div style="position: absolute; top: 10px; right: 10px;">
            <span style="font-size: 24px;" title="{theme_text}">{theme_icon}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        # Theme toggle at the top
        st.markdown("### 🎨 Theme")
        
        # Simple functional toggle button
        col_theme1, col_theme2 = st.columns([3, 1])
        
        with col_theme1:
            current_theme = "🌙 Dark Mode" if st.session_state.theme_mode == 'dark' else "☀️ Light Mode"
            st.write(f"**Active:** {current_theme}")
        
        with col_theme2:
            toggle_icon = "☀️" if st.session_state.theme_mode == 'dark' else "🌙"
            if st.button(toggle_icon, key="theme_toggle", help="Toggle theme", type="primary"):
                # Toggle the theme
                st.session_state.theme_mode = 'light' if st.session_state.theme_mode == 'dark' else 'dark'
                st.success(f"✨ Switched to {'Dark' if st.session_state.theme_mode == 'dark' else 'Light'} mode!")
                st.rerun()
        
        st.caption("💡 Click the icon to switch between light and dark themes")
        
        st.markdown("---")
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
        
        # Show uploaded files with page navigation
        if st.session_state.uploaded_files:
            st.subheader("📚 Uploaded Documents")
            
            for file_info in st.session_state.uploaded_files:
                with st.expander(f"📄 {file_info['name']} ({file_info['pages']} pages)"):
                    st.write(f"**Total chunks:** {file_info['chunks']}")
                    st.write(f"**Page range:** 1-{file_info['pages']}")
                    
                    # Quick page navigation
                    if file_info['pages'] <= 10:
                        page_buttons = st.columns(min(file_info['pages'], 5))
                        for i in range(min(file_info['pages'], 5)):
                            with page_buttons[i]:
                                if st.button(f"Page {i+1}", key=f"nav_{file_info['name']}_{i}"):
                                    st.info(f"� Navigate to page {i+1} in {file_info['name']}")
                    else:
                        selected_page = st.selectbox(
                            f"Jump to page in {file_info['name']}", 
                            range(1, file_info['pages'] + 1),
                            key=f"page_select_{file_info['name']}"
                        )
                        if st.button(f"Go to Page {selected_page}", key=f"go_page_{file_info['name']}"):
                            # Load and display the selected page content
                            page_content = load_page_content_from_pdf(file_info['name'], selected_page)
                            st.session_state[f'sidebar_page_content'] = {
                                'filename': file_info['name'],
                                'page': selected_page,
                                'content': page_content
                            }
                            st.session_state['show_sidebar_page'] = True
        
        # Bookmarks section
        st.subheader("🔖 Bookmarks")
        bookmarks = st.session_state.bookmark_manager.get_bookmarks()
        
        if bookmarks:
            for bookmark in bookmarks[-5:]:  # Show last 5 bookmarks
                with st.expander(f"Q: {bookmark['question'][:50]}..."):
                    st.write(f"**Answer:** {bookmark['answer']}")
                    st.write(f"**Date:** {bookmark['timestamp'][:10]}")
                    if st.button(f"Delete", key=f"del_{bookmark['id']}"):
                        st.session_state.bookmark_manager.delete_bookmark(bookmark['id'])
                        st.rerun()
        else:
            st.write("No bookmarks yet")
        
        # Clear bookmarks
        if st.button("🗑️ Clear All Bookmarks"):
            st.session_state.bookmark_manager.clear_all_bookmarks()
            st.rerun()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("🤖 Ask Questions")
        
        # Language selection
        col_lang1, col_lang2 = st.columns(2)
        with col_lang1:
            source_language = st.selectbox(
                "Input Language",
                ["Auto-detect", "English", "Spanish", "French", "German", "Chinese", "Japanese"],
                index=0
            )
        with col_lang2:
            target_language = st.selectbox(
                "Output Language",
                ["English", "Spanish", "French", "German", "Chinese", "Japanese"],
                index=0
            )
        
        # Question input
        question = st.text_area(
            "Enter your question:",
            placeholder="Ask anything about your uploaded documents...",
            height=100
        )
        
        # Voice input
        col_voice1, col_voice2 = st.columns([3, 1])
        with col_voice1:
            if st.button("🎤 Use Voice Input", type="secondary"):
                st.info("Voice input feature requires IBM Watson Speech-to-Text API credentials")
        
        with col_voice2:
            if st.button("🔍 Search", type="primary"):
                if question.strip():
                    process_question(question, source_language, target_language)
        
        # Display answer
        if st.session_state.current_answer:
            display_answer(st.session_state.current_answer)
        
        # Display page content selected from sidebar
        if st.session_state.get('show_sidebar_page', False):
            sidebar_page = st.session_state.get('sidebar_page_content')
            if sidebar_page:
                st.markdown("---")
                st.markdown(f"### 📄 {sidebar_page['filename']} - Page {sidebar_page['page']}")
                
                col_page1, col_page2 = st.columns([5, 1])
                with col_page1:
                    st.text_area(
                        "Page Content",
                        value=sidebar_page['content'],
                        height=300,
                        key="sidebar_page_display",
                        disabled=True
                    )
                with col_page2:
                    if st.button("❌ Close Page", key="close_sidebar_page"):
                        st.session_state['show_sidebar_page'] = False
                        if 'sidebar_page_content' in st.session_state:
                            del st.session_state['sidebar_page_content']
                        st.rerun()
    
    with col2:
        st.header("📊 Statistics")
        
        # Document stats
        total_docs = len(st.session_state.uploaded_files)
        total_chunks = st.session_state.vector_store.get_total_documents()
        total_bookmarks = st.session_state.bookmark_manager.get_bookmark_count()
        
        st.metric("📄 Documents", total_docs)
        st.metric("🔍 Text Chunks", total_chunks)
        st.metric("🔖 Bookmarks", total_bookmarks)
        
        # Service status
        st.subheader("🔧 Service Status")
        st.write(f"🤖 AI Model: {'✅ Ready' if st.session_state.ai_qa.qa_pipeline else '❌ Not Available'}")
        st.write(f"🎤 Speech-to-Text: {'✅ Available' if st.session_state.ibm_services.is_service_available('speech_to_text') else '❌ Not Configured'}")
        st.write(f"🌐 Translation: {'✅ Available' if st.session_state.ibm_services.is_service_available('language_translator') else '❌ Not Configured'}")
        
        # Show demo mode status
        if hasattr(st.session_state.ibm_services, 'demo_mode') and st.session_state.ibm_services.demo_mode:
            st.info("🔧 **Demo Mode Active**: Services are simulated. Add IBM Watson credentials to `.env` for full functionality.")

def process_uploaded_files(uploaded_files):
    """Process uploaded PDF files"""
    with st.spinner("Processing PDF files..."):
        # Initialize uploaded file data storage if not exists
        if 'uploaded_file_data' not in st.session_state:
            st.session_state.uploaded_file_data = []
        
        if 'processed_files' not in st.session_state:
            st.session_state.processed_files = []
        
        for uploaded_file in uploaded_files:
            # Check if file already processed
            if not any(f['name'] == uploaded_file.name for f in st.session_state.uploaded_files):
                # Store file data for later page retrieval
                file_bytes = uploaded_file.read()
                uploaded_file.seek(0)  # Reset file pointer
                
                # Store file data
                st.session_state.uploaded_file_data.append({
                    'name': uploaded_file.name,
                    'content': file_bytes
                })
                
                # Process PDF
                chunks = st.session_state.pdf_processor.extract_text_from_pdf(
                    uploaded_file, uploaded_file.name
                )
                
                if chunks:
                    # Add to vector store
                    st.session_state.vector_store.add_documents(chunks)
                    
                    # Add to uploaded files list
                    st.session_state.uploaded_files.append({
                        'name': uploaded_file.name,
                        'pages': max(chunk['page'] for chunk in chunks),
                        'chunks': len(chunks)
                    })
                    
                    # Add to processed files for easier access
                    st.session_state.processed_files.append({
                        'filename': uploaded_file.name,
                        'pages': max(chunk['page'] for chunk in chunks),
                        'chunks': chunks
                    })
                    
                    st.success(f"✅ Processed {uploaded_file.name} ({len(chunks)} chunks)")

def load_page_content_from_pdf(filename: str, page_num: int) -> str:
    """Load content from a specific page of a PDF file"""
    try:
        # Check if we have the processed files in session state
        if 'processed_files' in st.session_state:
            # Find the matching file
            for file_info in st.session_state.processed_files:
                if file_info['filename'] == filename:
                    # Get all chunks for this file and page
                    all_chunks = st.session_state.vector_store.get_all_chunks()
                    page_chunks = [chunk for chunk in all_chunks 
                                 if chunk.get('filename') == filename and chunk.get('page') == page_num]
                    
                    if page_chunks:
                        # Combine all chunks for this page
                        page_content = "\n\n".join([chunk['content'] for chunk in page_chunks])
                        return page_content
        
        # If not found in processed chunks, try to extract directly
        if 'uploaded_file_data' in st.session_state:
            for file_data in st.session_state.uploaded_file_data:
                if file_data['name'] == filename:
                    # Use PDF processor to get page text
                    page_text = st.session_state.pdf_processor.get_page_text(
                        io.BytesIO(file_data['content']), page_num
                    )
                    return page_text if page_text else "Content not available"
        
        return "Page content not found in current session"
        
    except Exception as e:
        return f"Error loading page content: {str(e)}"

def extract_key_phrases(text: str) -> List[str]:
    """Extract key phrases from text for highlighting"""
    import re
    
    # Remove common words and extract meaningful phrases
    words = re.findall(r'\b[A-Za-z]{4,}\b', text.lower())
    
    # Filter out common words
    stop_words = {'this', 'that', 'with', 'have', 'will', 'from', 'they', 'been', 'their', 'said', 'each', 'which', 'them', 'time', 'more', 'very', 'when', 'come', 'much', 'also', 'could', 'would', 'should', 'might', 'shall', 'must', 'does', 'done', 'about', 'after', 'before', 'during', 'through', 'against', 'above', 'below', 'between', 'among'}
    
    key_words = [word for word in words if word not in stop_words and len(word) > 4]
    
    # Return unique key phrases (limit to most relevant ones)
    return list(dict.fromkeys(key_words))[:5]

def process_question(question: str, source_lang: str, target_lang: str):
    """Process user question and generate answer"""
    with st.spinner("Analyzing your question..."):
        # Language detection and translation
        if source_lang != "Auto-detect" and source_lang != "English":
            # Translate question to English
            translated_question = st.session_state.ibm_services.translate_text(
                question, target_language='en', source_language=source_lang.lower()[:2]
            )
            if translated_question:
                question = translated_question
        
        # Search for relevant chunks
        relevant_chunks = st.session_state.vector_store.search(question, top_k=3)
        
        if not relevant_chunks:
            st.error("No relevant information found in your documents. Please upload some PDFs first.")
            return
        
        # Generate answer
        answer = st.session_state.ai_qa.generate_answer(question, relevant_chunks)
        
        # Format answer with sources
        formatted_answer = st.session_state.ai_qa.format_answer_with_sources(answer, relevant_chunks)
        
        # Translate answer back if needed
        if target_lang != "English":
            translated_answer = st.session_state.ibm_services.translate_text(
                answer, target_language=target_lang.lower()[:2]
            )
            if translated_answer:
                formatted_answer['answer'] = translated_answer
        
        # Store in session state
        st.session_state.current_question = question
        st.session_state.current_answer = formatted_answer

def display_answer(answer_data: Dict):
    """Display the answer with formatting"""
    st.markdown("""
    <div class="answer-box">
        <h3>💡 Answer</h3>
        <p>{}</p>
    </div>
    """.format(answer_data['answer']), unsafe_allow_html=True)
    
    # Sources
    if answer_data['sources']:
        st.markdown("""
        <div class="source-info">
            <h4>📚 Sources</h4>
        </div>
        """, unsafe_allow_html=True)
        
        # Add source navigation summary
        total_sources = len(answer_data['sources'])
        unique_files = len(set(source['filename'] for source in answer_data['sources']))
        page_range = f"{min(source['page'] for source in answer_data['sources'])}-{max(source['page'] for source in answer_data['sources'])}"
        
        st.info(f"📊 Found {total_sources} relevant sources from {unique_files} document(s) (Pages: {page_range})")
        
        for i, source in enumerate(answer_data['sources']):
            col_source1, col_source2 = st.columns([4, 1])
            with col_source1:
                st.write(f"📄 **{source['filename']}** - Page {source['page']} (Relevance: {source['score']:.2f})")
                # Show text snippet with better formatting
                if 'content' in source and source['content']:
                    preview = source['content'][:200] + "..." if len(source['content']) > 200 else source['content']
                    st.caption(f"💬 {preview}")
            with col_source2:
                if st.button(f"📖 View Page", key=f"view_page_{i}"):
                    # Load the actual page content
                    page_content = load_page_content_from_pdf(source['filename'], source['page'])
                    st.session_state[f'page_content_{i}'] = page_content
                    st.session_state[f'show_page_{i}'] = True
                    
            # Show page content if requested
            if st.session_state.get(f'show_page_{i}', False):
                with st.expander(f"📄 Page {source['page']} Content - {source['filename']}", expanded=True):
                    # Load fresh content if not cached
                    if f'page_content_{i}' not in st.session_state:
                        page_content = load_page_content_from_pdf(source['filename'], source['page'])
                        st.session_state[f'page_content_{i}'] = page_content
                    
                    current_content = st.session_state.get(f'page_content_{i}', 'Loading...')
                    
                    if current_content and current_content != 'Loading...':
                        st.markdown("**Full page content:**")
                        st.text_area(
                            "Page Text", 
                            value=current_content, 
                            height=300, 
                            key=f"page_display_{i}",
                            disabled=True
                        )
                        
                        # Add page navigation within the same document
                        col_nav1, col_nav2, col_nav3 = st.columns([1, 2, 1])
                        with col_nav1:
                            if source['page'] > 1:
                                if st.button(f"← Page {source['page']-1}", key=f"prev_page_{i}"):
                                    prev_content = load_page_content_from_pdf(source['filename'], source['page']-1)
                                    st.session_state[f'page_content_{i}'] = prev_content
                                    st.session_state[f'current_page_{i}'] = source['page']-1
                                    st.rerun()
                        
                        with col_nav2:
                            current_page = st.session_state.get(f'current_page_{i}', source['page'])
                            st.write(f"📖 **Page {current_page}** of {source['filename']}")
                        
                        with col_nav3:
                            # Get total pages from processed files
                            total_pages = None
                            if 'processed_files' in st.session_state:
                                for file_info in st.session_state.processed_files:
                                    if file_info['filename'] == source['filename']:
                                        total_pages = file_info['pages']
                                        break
                            
                            if total_pages and current_page < total_pages:
                                if st.button(f"Page {current_page+1} →", key=f"next_page_{i}"):
                                    next_content = load_page_content_from_pdf(source['filename'], current_page+1)
                                    st.session_state[f'page_content_{i}'] = next_content
                                    st.session_state[f'current_page_{i}'] = current_page+1
                                    st.rerun()
                        
                        # Add close button
                        if st.button(f"❌ Close", key=f"close_page_{i}"):
                            st.session_state[f'show_page_{i}'] = False
                            if f'page_content_{i}' in st.session_state:
                                del st.session_state[f'page_content_{i}']
                            if f'current_page_{i}' in st.session_state:
                                del st.session_state[f'current_page_{i}']
                            st.rerun()
                    else:
                        st.warning("Page content not available")
    
    # Action buttons
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔖 Save as Bookmark"):
            success = st.session_state.bookmark_manager.add_bookmark(
                st.session_state.current_question,
                answer_data['answer'],
                answer_data['sources']
            )
            if success:
                st.success("Bookmark saved!")
            else:
                st.error("Failed to save bookmark")
    
    with col2:
        if st.button("🖍️ Show Highlights"):
            if 'current_answer' in st.session_state and st.session_state.current_answer:
                # Get the first source for highlighting demo
                sources = st.session_state.current_answer['sources']
                if sources:
                    first_source = sources[0]
                    # Extract key phrases from the answer for highlighting
                    answer_text = st.session_state.current_answer['answer']
                    key_phrases = extract_key_phrases(answer_text)
                    
                    st.markdown("### 🖍️ PDF Highlights")
                    st.info(f"Highlighting key phrases in: **{first_source['filename']}** (Page {first_source['page']})")
                    
                    # Show which phrases would be highlighted
                    if key_phrases:
                        st.write("**Key phrases to highlight:**")
                        for phrase in key_phrases[:3]:  # Show top 3 phrases
                            st.code(phrase)
                        
                        # Simulate highlighting functionality
                        if st.button("✨ Generate Highlighted PDF"):
                            with st.spinner("Generating highlighted PDF..."):
                                # Check if we have the PDF file available in processed files
                                if 'processed_files' in st.session_state:
                                    matching_files = [f for f in st.session_state.processed_files 
                                                    if f['filename'] == first_source['filename']]
                                    
                                    if matching_files:
                                        st.success("✅ Highlighting simulation complete!")
                                        st.info("💡 Highlighting would be applied to the following phrases:")
                                        
                                        # Show highlighting preview
                                        for i, phrase in enumerate(key_phrases[:3]):
                                            color_map = {0: "🟡", 1: "🔵", 2: "🟣"}
                                            st.write(f"{color_map.get(i, '🟢')} **{phrase}**")
                                        
                                        st.markdown(f"""
                                        **Highlighting Summary:**
                                        - 📄 File: {first_source['filename']}
                                        - 📖 Page: {first_source['page']}
                                        - 🎯 Phrases: {len(key_phrases[:3])} highlighted
                                        """)
                                    else:
                                        st.warning("Original PDF file not found in session. Upload the PDF again to enable highlighting.")
                                else:
                                    st.warning("No PDF files in session. Upload PDFs first to enable highlighting.")
                    else:
                        st.warning("No suitable phrases found for highlighting")
                else:
                    st.warning("No sources available for highlighting")
            else:
                st.info("Ask a question first to enable highlighting")
    
    with col3:
        if st.button("🔄 Ask Follow-up"):
            st.session_state.current_question = ""
            st.session_state.current_answer = None
            st.rerun()

if __name__ == "__main__":
    main() 