import streamlit as st
import os

# Minimal StudyMate app for debugging
st.set_page_config(
    page_title="StudyMate - Minimal Test",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Test if basic Streamlit works
st.title("📚 StudyMate - Minimal Test Version")
st.write("If you can see this, Streamlit is working!")

# Test CSS
st.markdown("""
<style>
    .test-box {
        background: linear-gradient(90deg, #6C63FF 0%, #8B7CF6 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 1rem 0;
    }
</style>
<div class="test-box">
    <h2>✅ CSS Test Successful</h2>
    <p>If this box is purple with white text, CSS is working!</p>
</div>
""", unsafe_allow_html=True)

# Test sidebar
with st.sidebar:
    st.header("🔧 Debug Info")
    st.write(f"Streamlit version: {st.__version__}")
    st.write(f"Working directory: {os.getcwd()}")

# Test basic components
col1, col2 = st.columns(2)

with col1:
    st.subheader("📝 Basic Test")
    test_input = st.text_input("Type something:")
    if test_input:
        st.success(f"Input received: {test_input}")
    
    if st.button("Test Button"):
        st.balloons()
        st.success("Button works!")

with col2:
    st.subheader("📊 Component Test")
    slider_val = st.slider("Test slider:", 0, 100, 50)
    st.write(f"Slider value: {slider_val}")
    
    option = st.selectbox("Choose option:", ["Option 1", "Option 2", "Option 3"])
    st.write(f"Selected: {option}")

# Test error handling
st.subheader("🔍 Error Handling Test")
try:
    st.success("✅ No errors in basic initialization")
except Exception as e:
    st.error(f"❌ Error: {str(e)}")

# Instructions
st.markdown("---")
st.markdown("""
### 🎯 If you can see this content:
- ✅ Streamlit is loading properly
- ✅ Basic components work
- ✅ CSS styling is applied
- ✅ No initialization errors

### 🔧 If you still see a blank page:
1. Check browser console (F12)
2. Try a different browser
3. Clear cache and cookies
4. Try incognito mode
""")
