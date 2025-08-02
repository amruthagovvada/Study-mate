# 🔧 IBM Watson Services Configuration Guide

## 📋 **CONFIGURATION STEPS**

### **Step 1: Create IBM Cloud Account & Services**

1. **Sign up for IBM Cloud**: https://cloud.ibm.com/registration
2. **Create Speech to Text Service**:
   - Go to IBM Cloud Catalog
   - Search for "Speech to Text"
   - Click "Create" 
   - Choose "Lite" plan (free tier)
3. **Create Natural Language Understanding Service**:
   - Search for "Natural Language Understanding"
   - Click "Create"
   - Choose "Lite" plan (free tier)

### **Step 2: Get Your API Credentials**

#### **For Speech to Text:**
1. Go to IBM Cloud Dashboard → Resource List
2. Click on your Speech to Text service
3. Go to "Manage" tab
4. Copy:
   - **API Key** 
   - **URL** (e.g., https://api.us-south.speech-to-text.watson.cloud.ibm.com/instances/xxxxx)

#### **For Natural Language Understanding:**
1. Go to your NLU service in IBM Cloud
2. Go to "Manage" tab  
3. Copy:
   - **API Key**
   - **URL** (e.g., https://api.us-south.natural-language-understanding.watson.cloud.ibm.com/instances/xxxxx)

### **Step 3: Configure Environment Variables**

Create a `.env` file in your StudyMate project root with your actual credentials:

```env
# IBM Watson Speech-to-Text
IBM_WATSON_API_KEY=your_actual_speech_to_text_api_key_here
IBM_WATSON_URL=your_actual_speech_to_text_url_here

# IBM Watson Natural Language Understanding  
IBM_NLU_API_KEY=your_actual_nlu_api_key_here
IBM_NLU_URL=your_actual_nlu_url_here

# HuggingFace Model Configuration (already working)
HUGGINGFACE_MODEL=mistralai/Mistral-7B-Instruct-v0.2
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Application Settings
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
TOP_K_RESULTS=3
```

---

## 🚀 **QUICK SETUP OPTIONS**

### **Option A: Manual Configuration**
1. Follow steps above to get IBM Cloud credentials
2. Create `.env` file with your credentials
3. Restart StudyMate app

### **Option B: Test Mode Setup**  
I can configure StudyMate to work in "demo mode" without requiring IBM Cloud credentials.

### **Option C: Alternative Services**
Use free alternatives like OpenAI Whisper for speech-to-text.

---

## 🔍 **CURRENT STATUS CHECK**

Let me check what's currently configured and provide specific guidance...
