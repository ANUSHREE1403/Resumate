"""
Features Page - Resumate
"""

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Features - Resumate",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600&family=Inter:wght@300;400;500&family=Dancing+Script:wght@400;500;600&display=swap');
        
        .stApp {
            background: linear-gradient(135deg, #f0fdf4 0%, #fdf2f8 50%, #f0fdf4 100%) !important;
        }
        
        .main {
            font-family: 'Inter', sans-serif;
            background: transparent !important;
        }
        
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        .feature-card {
            background: rgba(255, 255, 255, 0.7);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 2rem;
            margin: 1rem 0;
            box-shadow: 0 4px 16px rgba(209, 250, 229, 0.15);
            border: 1px solid rgba(209, 250, 229, 0.3);
        }
    </style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown("""
        <div style="text-align: center; padding: 2rem 0 1rem 0;">
            <h1 style="font-size: 3rem; margin-bottom: 0.5rem; color: #5a6c7d; font-weight: 300; letter-spacing: -1px; font-family: 'Poppins', sans-serif;">
                Features
            </h1>
        </div>
    """, unsafe_allow_html=True)
    
    # Features grid
    col1, col2 = st.columns(2)
    
    features = [
        {
            "title": "Role-Aware Analysis",
            "description": "Analyze your resume against 20+ specific job roles across IT, Sales, Marketing, and more. Get targeted feedback for your dream position."
        },
        {
            "title": "Smart Resume Parsing",
            "description": "Automatically extract and structure content from PDF and DOCX files. Our AI identifies key sections like skills, experience, and education."
        },
        {
            "title": "ATS Scoring",
            "description": "Get an explainable ATS compatibility score (0-100) with detailed breakdowns. Understand exactly why your resume scores the way it does."
        },
        {
            "title": "ML-Powered Insights",
            "description": "Advanced NLP and embedding-based similarity matching finds keywords even with variations. Semantic analysis ensures nothing is missed."
        },
        {
            "title": "Actionable Feedback",
            "description": "Receive specific suggestions: missing keywords, bullet point improvements, structural tips, and prioritized action items."
        },
        {
            "title": "Downloadable Reports",
            "description": "Get professional PDF feedback reports you can save, share, or reference during interviews. Perfect for tracking your progress."
        }
    ]
    
    with col1:
        for i in range(0, len(features), 2):
            st.markdown(f"""
                <div class="feature-card">
                    <h3 style="color: #475569; font-weight: 500; font-size: 1.3rem; margin-bottom: 0.8rem; font-family: 'Poppins', sans-serif;">
                        {features[i]['title']}
                    </h3>
                    <p style="color: #64748b; line-height: 1.7; font-size: 0.95rem;">
                        {features[i]['description']}
                    </p>
                </div>
            """, unsafe_allow_html=True)
    
    with col2:
        for i in range(1, len(features), 2):
            st.markdown(f"""
                <div class="feature-card">
                    <h3 style="color: #475569; font-weight: 500; font-size: 1.3rem; margin-bottom: 0.8rem; font-family: 'Poppins', sans-serif;">
                        {features[i]['title']}
                    </h3>
                    <p style="color: #64748b; line-height: 1.7; font-size: 0.95rem;">
                        {features[i]['description']}
                    </p>
                </div>
            """, unsafe_allow_html=True)
    
    # Navigation
    st.markdown("<br><br>", unsafe_allow_html=True)
    col_nav1, col_nav2, col_nav3 = st.columns(3)
    
    with col_nav1:
        if st.button("← Back to Welcome", use_container_width=True):
            st.switch_page("pages/1_Welcome.py")
    
    with col_nav2:
        if st.button("Upload Resume", use_container_width=True):
            st.switch_page("pages/3_Upload_Resume.py")
    
    with col_nav3:
        if st.button("About Us →", use_container_width=True):
            st.switch_page("pages/4_About.py")

if __name__ == "__main__":
    main()
