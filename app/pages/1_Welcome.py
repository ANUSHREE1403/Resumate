"""
Welcome Page - Resumate
"""

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Welcome - Resumate",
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
    </style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown("""
        <div style="text-align: center; padding: 3rem 0 2rem 0;">
            <h1 style="font-size: 4rem; margin-bottom: 0.5rem; color: #5a6c7d; font-weight: 300; letter-spacing: -1px; font-family: 'Poppins', sans-serif;">
                Resumate
            </h1>
            <p style="font-size: 1.5rem; color: #94a3b8; margin-top: 0; font-weight: 400; font-family: 'Dancing Script', cursive;">
                Your resume's best mate
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # Main content
    col1, col2, col3 = st.columns([1, 2.5, 1])
    
    with col2:
        st.markdown("""
            <div style="background: rgba(255, 255, 255, 0.7); backdrop-filter: blur(10px); 
                        border-radius: 24px; padding: 4rem; margin-bottom: 2rem;
                        box-shadow: 0 8px 32px rgba(209, 250, 229, 0.15);
                        border: 1px solid rgba(209, 250, 229, 0.3); text-align: center;">
                <h2 style="color: #475569; margin-bottom: 1.5rem; font-weight: 400; font-size: 2rem; font-family: 'Poppins', sans-serif;">
                    Welcome to Resumate
                </h2>
                <p style="color: #64748b; margin-bottom: 2rem; font-size: 1.1rem; line-height: 1.8;">
                    Transform your resume into an ATS-friendly masterpiece. Get instant, 
                    actionable feedback tailored to your target role.
                </p>
                <p style="color: #94a3b8; font-size: 1rem; margin-bottom: 2rem;">
                    Whether you're applying for IT roles, Sales positions, Marketing jobs, 
                    or any other field, Resumate helps you optimize your resume for success.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Navigation buttons
        col_btn1, col_btn2, col_btn3 = st.columns(3)
        
        with col_btn1:
            if st.button("View Features", use_container_width=True):
                st.switch_page("pages/2_Features.py")
        
        with col_btn2:
            if st.button("Upload Resume", use_container_width=True):
                st.switch_page("pages/3_Upload_Resume.py")
        
        with col_btn3:
            if st.button("About Us", use_container_width=True):
                st.switch_page("pages/4_About.py")

if __name__ == "__main__":
    main()
