import streamlit as st


def render():
    
    # Landing page CSS
    st.markdown("""
    <style>
        .main-header {
            text-align: center;
            position: relative;
            overflow: hidden;
            padding: 4rem 2rem;
            background: linear-gradient(125deg, #171c35 0%, #29225f 52%, #12395d 100%);
            color: white;
            border: 1px solid rgba(142, 177, 255, .34);
            border-radius: 20px;
            margin-bottom: 2rem;
            animation: neon-pulse 4s ease-in-out infinite;
        }
        .main-header h1 {
            font-size: clamp(2.5rem, 5vw, 4.25rem);
            font-weight: 700;
            margin-bottom: 0.5rem;
            letter-spacing: -0.06em;
            animation: title-shimmer 5s linear infinite;
            background: linear-gradient(90deg, #ffffff 15%, #bcecff 50%, #ffffff 85%);
            background-size: 220% auto;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .main-header h3 { font-family: "Instrument Serif", Georgia, serif; font-size: 1.55rem; font-style: italic; font-weight: 400; }
        .main-header::after {
            content: "AI CAREER INTELLIGENCE // ONLINE";
            display: inline-block;
            margin-top: 1rem;
            padding: .4rem .75rem;
            border: 1px solid rgba(150, 228, 255, .45);
            border-radius: 999px;
            color: #aee8ff;
            font-family: "DM Mono", monospace;
            font-size: .72rem;
            letter-spacing: .12em;
            animation: status-glow 2.4s ease-in-out infinite;
        }
        @keyframes status-glow {
            50% { border-color: #b9a4ff; color: #e8e2ff; box-shadow: 0 0 18px rgba(128, 105, 255, .52); }
        }
        @keyframes title-shimmer { to { background-position: 220% center; } }
    </style>
    """, unsafe_allow_html=True)
    
    # Hero Section
    st.markdown("""
    <div class="main-header">
        <h1>🎯 ATS Resume Scorer</h1>
        <h3>Optimize Your Resume for Applicant Tracking Systems</h3>
        <p>Get instant feedback on your resume's ATS compatibility with AI-powered analysis</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Call-to-Action Button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Start Analyzing Your Resume", use_container_width=True, type="primary"):
            st.session_state.current_view = 'scorer'
            st.rerun()
    
    st.markdown("---")
    
    # Features Overview
    st.markdown("## ✨ Key Features")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        ### 📊 Comprehensive Scoring
        Get detailed scores across 5 key dimensions:
        - Formatting (20%)
        - Keywords & Skills (25%)
        - Content Quality (25%)
        - Skill Validation (15%)
        - ATS Compatibility (15%)
        """)
    
    with col2:
        st.markdown("""
        ### 🔍 Skill Validation
        Verify that your claimed skills are demonstrated in your projects and experience using AI-powered semantic analysis.
        
        **No more empty claims!**
        """)
    
    with col3:
        st.markdown("""
        ### 🔒 Privacy First
        All analysis runs locally with no external API calls. Your resume data never leaves your system.
        
        **100% Private & Secure**
        """)
    
    st.markdown("---")
    
    # How It Works
    st.markdown("## 🚀 How It Works")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        #### 1️⃣ Upload Your Resume
        Support for PDF, DOC, and DOCX formats
        """)
    
    with col2:
        st.markdown("""
        #### 2️⃣ AI Analysis
        Our local AI models analyze your resume across multiple dimensions
        """)
    
    with col3:
        st.markdown("""
        #### 3️⃣ Get Actionable Feedback
        Receive detailed recommendations to improve your resume
        """)
