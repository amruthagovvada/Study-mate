import streamlit as st
import time
import datetime

# Simple Streamlit app for testing browser compatibility
st.set_page_config(
    page_title="Browser Test - StudyMate",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for testing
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
    
    .test-box {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #6C63FF;
        margin: 1rem 0;
    }
    
    .success-indicator {
        background: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 8px;
        border: 1px solid #c3e6cb;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🧪 Browser Compatibility Test</h1>
    <p>Testing Streamlit rendering across different browsers</p>
</div>
""", unsafe_allow_html=True)

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.header("🔍 Browser Detection Test")
    
    # JavaScript to detect browser info
    browser_info = st.empty()
    
    # Test basic Streamlit components
    st.subheader("📝 Basic Components Test")
    
    # Text input
    user_input = st.text_input("Enter some text:", placeholder="Type here to test input...")
    
    # Selectbox
    browser_choice = st.selectbox(
        "What browser are you using?",
        ["Chrome", "Brave", "Firefox", "Edge", "Safari", "Other"]
    )
    
    # Slider
    test_value = st.slider("Test slider:", 0, 100, 50)
    
    # Button
    if st.button("🚀 Test Button"):
        st.success("✅ Button clicked successfully!")
        st.balloons()
    
    # Checkbox
    show_advanced = st.checkbox("Show advanced tests")
    
    if show_advanced:
        st.subheader("🔧 Advanced Tests")
        
        # File uploader
        uploaded_file = st.file_uploader("Test file upload:", type=['txt', 'pdf', 'csv'])
        
        # Tabs
        tab1, tab2, tab3 = st.tabs(["Tab 1", "Tab 2", "Tab 3"])
        
        with tab1:
            st.write("✅ Tab 1 content is visible")
            
        with tab2:
            st.write("✅ Tab 2 content is visible")
            
        with tab3:
            st.write("✅ Tab 3 content is visible")
        
        # Metrics
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.metric("Test Metric 1", "42", "1.2%")
        with col_b:
            st.metric("Test Metric 2", "123", "-2.1%")
        with col_c:
            st.metric("Test Metric 3", "567", "5.4%")

with col2:
    st.header("📊 Live Status")
    
    # Real-time clock
    time_placeholder = st.empty()
    
    # Status indicators
    st.markdown("""
    <div class="success-indicator">
        <h4>✅ Rendering Status</h4>
        <p>If you can see this box with green background, CSS is working!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Display current values
    st.subheader("🔢 Current Values")
    if user_input:
        st.write(f"**Input:** {user_input}")
    
    st.write(f"**Browser:** {browser_choice}")
    st.write(f"**Slider:** {test_value}")
    
    # System info
    st.subheader("💻 System Info")
    st.write(f"**Streamlit Version:** {st.__version__}")
    st.write(f"**Current Time:** {datetime.datetime.now().strftime('%H:%M:%S')}")

# Sidebar tests
with st.sidebar:
    st.header("🎯 Sidebar Test")
    st.write("If you can see this, the sidebar is working!")
    
    # Progress bar
    progress_bar = st.progress(0)
    for i in range(101):
        progress_bar.progress(i)
        time.sleep(0.01)
    
    st.success("✅ Sidebar components working!")

# JavaScript injection test
st.subheader("🔬 JavaScript Test")
js_test = st.empty()

# Inject JavaScript to get browser info
components_js = """
<script>
const userAgent = navigator.userAgent;
const browserName = (function() {
    if (userAgent.includes('Chrome') && !userAgent.includes('Edg')) return 'Chrome';
    if (userAgent.includes('Brave')) return 'Brave';
    if (userAgent.includes('Firefox')) return 'Firefox';
    if (userAgent.includes('Edg')) return 'Edge';
    if (userAgent.includes('Safari') && !userAgent.includes('Chrome')) return 'Safari';
    return 'Unknown';
})();

document.getElementById('browser-info').innerHTML = 
    `<strong>Detected Browser:</strong> ${browserName}<br>
     <strong>User Agent:</strong> ${userAgent.substring(0, 100)}...`;
</script>

<div id="browser-info" style="background: #e3f2fd; padding: 1rem; border-radius: 8px;">
    <em>Loading browser information...</em>
</div>
"""

st.markdown(components_js, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
### 🔍 Troubleshooting Guide

**If you see this content clearly:**
- ✅ Streamlit is loading properly
- ✅ CSS styling is working
- ✅ JavaScript components are functional

**If you see a blank screen:**
1. Check browser console for errors (F12)
2. Try clearing cache and cookies
3. Disable browser extensions temporarily
4. Try incognito/private mode
5. Check if antivirus/firewall is blocking localhost

**Browser-specific issues:**
- **Chrome/Brave:** Clear site data, disable extensions
- **Firefox:** Check enhanced tracking protection
- **Edge:** Reset browser settings if needed
""")
