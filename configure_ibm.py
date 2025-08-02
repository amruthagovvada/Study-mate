#!/usr/bin/env python3
"""
IBM Watson Configuration Helper for StudyMate
"""

import os
from dotenv import load_dotenv

def check_current_config():
    """Check the current configuration status"""
    load_dotenv()
    
    print("🔍 Current IBM Watson Configuration Status")
    print("=" * 50)
    
    # Check Speech-to-Text
    stt_key = os.getenv('IBM_WATSON_API_KEY', '').strip()
    stt_url = os.getenv('IBM_WATSON_URL', '').strip()
    
    if stt_key and stt_url:
        print("✅ Speech-to-Text: Configured")
        print(f"   API Key: {stt_key[:8]}..." if len(stt_key) > 8 else f"   API Key: {stt_key}")
        print(f"   URL: {stt_url}")
    else:
        print("❌ Speech-to-Text: Not configured (running in demo mode)")
    
    # Check NLU/Translation
    nlu_key = os.getenv('IBM_NLU_API_KEY', '').strip()
    nlu_url = os.getenv('IBM_NLU_URL', '').strip()
    
    if nlu_key and nlu_url:
        print("✅ Translation: Configured")
        print(f"   API Key: {nlu_key[:8]}..." if len(nlu_key) > 8 else f"   API Key: {nlu_key}")
        print(f"   URL: {nlu_url}")
    else:
        print("❌ Translation: Not configured (running in demo mode)")
    
    print("\n🎯 Configuration Options:")
    print("1. Keep demo mode (no setup required)")
    print("2. Set up IBM Watson services (full functionality)")
    print("3. Use alternative services")

def show_setup_guide():
    """Show step-by-step setup guide"""
    print("\n🚀 IBM Watson Setup Guide")
    print("=" * 50)
    
    print("\n📋 Step 1: Create IBM Cloud Account")
    print("   • Go to: https://cloud.ibm.com/registration")
    print("   • Sign up for free account")
    
    print("\n📋 Step 2: Create Services")
    print("   • Search for 'Speech to Text' → Create (Lite plan)")
    print("   • Search for 'Natural Language Understanding' → Create (Lite plan)")
    
    print("\n📋 Step 3: Get Credentials")
    print("   • Go to each service → Manage tab")
    print("   • Copy API Key and URL")
    
    print("\n📋 Step 4: Update .env file")
    print("   • Open .env file in StudyMate folder")
    print("   • Replace placeholder values with your credentials")
    
    print("\n📝 Example .env configuration:")
    print("""
# IBM Watson Speech-to-Text Credentials
IBM_WATSON_API_KEY=your_actual_api_key_here
IBM_WATSON_URL=https://api.us-south.speech-to-text.watson.cloud.ibm.com/instances/your_instance_id

# IBM Watson Natural Language Understanding Credentials  
IBM_NLU_API_KEY=your_actual_nlu_api_key_here
IBM_NLU_URL=https://api.us-south.natural-language-understanding.watson.cloud.ibm.com/instances/your_instance_id
    """)

def test_configuration():
    """Test the current configuration"""
    print("\n🧪 Testing Configuration...")
    
    try:
        from utils.ibm_services import IBMServices
        services = IBMServices()
        
        print(f"🎤 Speech-to-Text: {'✅ Available' if services.is_service_available('speech_to_text') else '❌ Not Available'}")
        print(f"🌐 Translation: {'✅ Available' if services.is_service_available('language_translator') else '❌ Not Available'}")
        
        if hasattr(services, 'demo_mode') and services.demo_mode:
            print("\n🔧 Demo Mode Active: All features work in simulation mode")
            print("   • Voice input shows demo transcription")
            print("   • Translation shows demo translation")
        else:
            print("\n🎉 Full IBM Watson integration active!")
            
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")

def main():
    """Main configuration helper"""
    print("🔧 IBM Watson Configuration Helper")
    print("StudyMate - AI Academic Assistant")
    print("=" * 50)
    
    while True:
        print("\nChoose an option:")
        print("1. Check current configuration")
        print("2. Show setup guide")
        print("3. Test configuration")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            check_current_config()
        elif choice == '2':
            show_setup_guide()
        elif choice == '3':
            test_configuration()
        elif choice == '4':
            print("\n👋 Configuration helper complete!")
            print("🚀 Run 'streamlit run app.py' to start StudyMate")
            break
        else:
            print("❌ Invalid choice. Please enter 1-4.")

if __name__ == "__main__":
    main()
