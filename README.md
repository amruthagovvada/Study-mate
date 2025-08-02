# 📚 StudyMate - AI Academic Assistant

A powerful AI-powered web application for students to upload multiple PDFs (lecture notes, textbooks, papers), ask natural-language questions (via voice or text), and receive direct, referenced answers with in-PDF highlights.

## 🎯 Features

### Core Functionality
- **📄 PDF Upload & Processing**: Upload multiple PDFs with automatic text extraction
- **🔎 Semantic Search**: FAISS-powered vector search with sentence transformers
- **🤖 AI Q&A**: HuggingFace-powered question answering with context
- **🖍️ PDF Highlighting**: Automatic highlighting of relevant text in source PDFs
- **🔖 Bookmark System**: Save and manage Q&A sessions
- **🗣️ Voice Input**: IBM Watson Speech-to-Text integration
- **🌐 Multilingual Support**: IBM Watson Language Translator for multiple languages

### Technical Stack
- **Frontend**: Streamlit (Python web framework)
- **PDF Processing**: PyMuPDF (fitz)
- **Vector Search**: FAISS + Sentence Transformers
- **AI Models**: HuggingFace Transformers
- **Speech Services**: IBM Watson Speech-to-Text
- **Translation**: IBM Watson Language Translator

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd studymate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   # Copy the example environment file
   cp env_example.txt .env
   
   # Edit .env with your API keys
   # IBM Watson API Credentials
   IBM_WATSON_API_KEY=your_ibm_watson_api_key_here
   IBM_WATSON_URL=https://api.us-south.speech-to-text.watson.cloud.ibm.com/instances/your_instance_id
   IBM_TRANSLATOR_API_KEY=your_ibm_translator_api_key_here
   IBM_TRANSLATOR_URL=https://api.us-south.language-translator.watson.cloud.ibm.com/instances/your_instance_id
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8501`

## 🔧 Configuration

### IBM Watson Services Setup

1. **Speech-to-Text Service**
   - Go to [IBM Watson Speech-to-Text](https://cloud.ibm.com/catalog/services/speech-to-text)
   - Create a new service instance
   - Get your API key and URL

2. **Language Translator Service**
   - Go to [IBM Watson Language Translator](https://cloud.ibm.com/catalog/services/language-translator)
   - Create a new service instance
   - Get your API key and URL

### Model Configuration
You can customize the AI models used:

```python
# In utils/ai_qa.py
HUGGINGFACE_MODEL = "microsoft/DialoGPT-medium"  # Change to your preferred model

# In utils/vector_store.py
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"  # Change embedding model
```

## 📖 Usage Guide

### 1. Upload PDFs
- Use the sidebar to upload multiple PDF files
- The system will automatically extract text and create embeddings
- Progress is shown for each file

### 2. Ask Questions
- Type your question in the text area
- Select input and output languages for multilingual support
- Click "Search" to get AI-generated answers

### 3. Voice Input
- Click "Use Voice Input" to record your question
- Requires IBM Watson Speech-to-Text API credentials

### 4. Manage Bookmarks
- Save important Q&A sessions as bookmarks
- View and delete bookmarks from the sidebar
- Bookmarks include question, answer, and source information

### 5. View Sources
- Each answer shows source PDF files and page numbers
- Relevance scores indicate how well the source matches your question

## 🏗️ Project Structure

```
studymate/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── env_example.txt            # Environment variables template
├── README.md                  # This file
├── .streamlit/
│   └── config.toml           # Streamlit configuration
└── utils/
    ├── pdf_processor.py       # PDF text extraction and highlighting
    ├── vector_store.py        # FAISS vector search implementation
    ├── ai_qa.py              # HuggingFace Q&A model
    ├── ibm_services.py       # IBM Watson services integration
    └── bookmark_manager.py   # Bookmark system management
```

## 🔍 Key Components

### PDF Processor (`utils/pdf_processor.py`)
- Extracts text from PDF files page by page
- Splits text into manageable chunks
- Handles PDF highlighting for answer visualization

### Vector Store (`utils/vector_store.py`)
- FAISS index for fast semantic search
- Sentence transformer embeddings
- Metadata preservation for source tracking

### AI Q&A (`utils/ai_qa.py`)
- HuggingFace transformer models for question answering
- Context-aware answer generation
- Fallback mechanisms for reliability

### IBM Services (`utils/ibm_services.py`)
- Speech-to-text conversion
- Language detection and translation
- Service availability checking

### Bookmark Manager (`utils/bookmark_manager.py`)
- Persistent storage of Q&A sessions
- Search and filter capabilities
- JSON-based data management

## 🎨 Customization

### Styling
The application uses custom CSS for styling. You can modify the styles in `app.py`:

```css
.main-header {
    background: linear-gradient(90deg, #6C63FF 0%, #8B7CF6 100%);
    /* Customize colors and layout */
}
```

### Theme Configuration
Edit `.streamlit/config.toml` to customize the Streamlit theme:

```toml
[theme]
primaryColor = "#6C63FF"
backgroundColor = "#F5F7FA"
secondaryBackgroundColor = "#FFFFFF"
textColor = "#262730"
font = "sans serif"
```

## 🚨 Troubleshooting

### Common Issues

1. **Model Loading Errors**
   - Ensure you have sufficient RAM (at least 4GB recommended)
   - Try using smaller models for faster loading

2. **IBM Watson API Errors**
   - Verify your API keys and URLs are correct
   - Check your IBM Cloud account status

3. **PDF Processing Issues**
   - Ensure PDFs are not password-protected
   - Check that PDFs contain extractable text

4. **Memory Issues**
   - Reduce chunk size in PDF processor
   - Use smaller embedding models

### Performance Tips

- Use SSD storage for faster file operations
- Increase system RAM for better model performance
- Consider using GPU acceleration for AI models

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io/) for the web framework
- [HuggingFace](https://huggingface.co/) for AI models
- [IBM Watson](https://www.ibm.com/watson) for speech and translation services
- [FAISS](https://github.com/facebookresearch/faiss) for vector search
- [PyMuPDF](https://pymupdf.readthedocs.io/) for PDF processing

## 📞 Support

For support and questions:
- Create an issue in the repository
- Check the troubleshooting section
- Review the IBM Watson documentation for API issues 