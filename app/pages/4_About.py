"""
About Page - Resumate
"""

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="About - Resumate",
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
        
        .about-card {
            background: rgba(255, 255, 255, 0.7);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 2.5rem;
            margin: 1.5rem 0;
            box-shadow: 0 4px 16px rgba(209, 250, 229, 0.15);
            border: 1px solid rgba(209, 250, 229, 0.3);
        }
        
        .contact-link {
            display: inline-block;
            padding: 0.8rem 1.5rem;
            margin: 0.5rem;
            background: linear-gradient(135deg, #d1fae5 0%, #f9d5e5 100%);
            color: #5a6c7d;
            text-decoration: none;
            border-radius: 12px;
            transition: all 0.3s ease;
            font-weight: 500;
        }
        
        .contact-link:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(249, 213, 229, 0.3);
        }
    </style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown("""
        <div style="text-align: center; padding: 2rem 0 1rem 0;">
            <h1 style="font-size: 3rem; margin-bottom: 0.5rem; color: #5a6c7d; font-weight: 300; letter-spacing: -1px; font-family: 'Poppins', sans-serif;">
                About Resumate
            </h1>
        </div>
    """, unsafe_allow_html=True)
    
    # Main content
    col1, col2, col3 = st.columns([1, 2.5, 1])
    
    with col2:
        # About section
        st.markdown("""
            <div class="about-card">
                <h2 style="color: #475569; font-weight: 500; font-size: 1.5rem; margin-bottom: 1rem; font-family: 'Poppins', sans-serif;">
                    Our Mission
                </h2>
                <p style="color: #64748b; line-height: 1.8; font-size: 1rem; margin-bottom: 1.5rem;">
                    Resumate was created to help job seekers optimize their resumes for Applicant Tracking Systems (ATS). 
                    We believe everyone deserves a fair chance at their dream job, and that starts with an ATS-friendly resume.
                </p>
                <p style="color: #64748b; line-height: 1.8; font-size: 1rem;">
                    Using advanced NLP, ML embeddings, and role-specific analysis, Resumate provides actionable feedback 
                    that helps you improve your resume's ATS compatibility and increase your chances of landing interviews.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Technology section
        st.markdown("""
            <div class="about-card">
                <h2 style="color: #475569; font-weight: 500; font-size: 1.5rem; margin-bottom: 1rem; font-family: 'Poppins', sans-serif;">
                    Built With
                </h2>
                <p style="color: #64748b; line-height: 1.8; font-size: 1rem;">
                    Resumate leverages cutting-edge technologies including Python, Streamlit, NLP libraries, 
                    sentence transformers, and Supabase for a seamless, powerful resume analysis experience.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Contact section
        st.markdown("""
            <div class="about-card" style="text-align: center;">
                <h2 style="color: #475569; font-weight: 500; font-size: 1.5rem; margin-bottom: 1.5rem; font-family: 'Poppins', sans-serif;">
                    Get In Touch
                </h2>
                <p style="color: #64748b; line-height: 1.8; font-size: 1rem; margin-bottom: 2rem;">
                    Have questions, feedback, or want to collaborate? We'd love to hear from you!
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Contact info section
        st.markdown("""
            <div style="text-align: center; margin-top: 2rem;">
                <h3 style="color: #475569; font-weight: 500; font-size: 1.2rem; margin-bottom: 1.5rem; font-family: 'Poppins', sans-serif;">
                    Connect With Us
                </h3>
            </div>
        """, unsafe_allow_html=True)
        
        # Contact links in a more visible format
        contact_info = [
            {"label": "GitHub", "url": "https://github.com/yourusername/resumate", "icon": ""},
            {"label": "LinkedIn", "url": "https://linkedin.com/in/yourprofile", "icon": ""},
            {"label": "Email", "url": "mailto:contact@resumate.com", "icon": ""}
        ]
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
                <div style="text-align: center;">
                    <div style="font-size: 2rem; margin-bottom: 0.5rem;">{contact_info[0]['icon']}</div>
                    <a href="{contact_info[0]['url']}" target="_blank" style="display: inline-block; padding: 0.8rem 1.5rem; margin: 0.5rem; background: linear-gradient(135deg, #d1fae5 0%, #f9d5e5 100%); color: #5a6c7d; text-decoration: none; border-radius: 12px; transition: all 0.3s ease; font-weight: 500;">
                        {contact_info[0]['label']}
                    </a>
                </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
                <div style="text-align: center;">
                    <div style="font-size: 2rem; margin-bottom: 0.5rem;">{contact_info[1]['icon']}</div>
                    <a href="{contact_info[1]['url']}" target="_blank" style="display: inline-block; padding: 0.8rem 1.5rem; margin: 0.5rem; background: linear-gradient(135deg, #d1fae5 0%, #f9d5e5 100%); color: #5a6c7d; text-decoration: none; border-radius: 12px; transition: all 0.3s ease; font-weight: 500;">
                        {contact_info[1]['label']}
                    </a>
                </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
                <div style="text-align: center;">
                    <div style="font-size: 2rem; margin-bottom: 0.5rem;">{contact_info[2]['icon']}</div>
                    <a href="{contact_info[2]['url']}" style="display: inline-block; padding: 0.8rem 1.5rem; margin: 0.5rem; background: linear-gradient(135deg, #d1fae5 0%, #f9d5e5 100%); color: #5a6c7d; text-decoration: none; border-radius: 12px; transition: all 0.3s ease; font-weight: 500;">
                        {contact_info[2]['label']}
                    </a>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("""
            <div style="text-align: center; margin-top: 2rem; padding: 1.5rem; background: rgba(255, 255, 255, 0.5); border-radius: 12px;">
                <p style="color: #94a3b8; font-size: 0.9rem; margin: 0;">
                    <strong>Note:</strong> Update the contact links above with your actual GitHub username, LinkedIn profile, and email address.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    # Navigation
    st.markdown("<br><br>", unsafe_allow_html=True)
    col_nav1, col_nav2, col_nav3 = st.columns(3)
    
    with col_nav1:
        if st.button("← Upload Resume", use_container_width=True):
            st.switch_page("pages/3_Upload_Resume.py")
    
    with col_nav2:
        if st.button("Welcome", use_container_width=True):
            st.switch_page("pages/1_Welcome.py")
    
    with col_nav3:
        if st.button("Features →", use_container_width=True):
            st.switch_page("pages/2_Features.py")

if __name__ == "__main__":
    main()
