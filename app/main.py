"""
Resumate - Main Streamlit Application
Your resume's best mate
"""

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Resumate - Your Resume's Best Mate",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items=None
)

# Custom CSS with very light mint green and baby pink colors + Dynamic animations
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600&family=Inter:wght@300;400;500&family=Dancing+Script:wght@400;500;600&display=swap');
        
        /* Animated gradient background - darker shades */
        .stApp {
            background: linear-gradient(135deg, #dcfce7 0%, #fce7f3 50%, #dcfce7 100%) !important;
            animation: gradientShift 15s ease infinite;
            background-size: 200% 200% !important;
        }
        
        @keyframes gradientShift {
            0% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }
        
        /* Fade-in animation for content */
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateX(-20px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }
        
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }
        
        .main {
            font-family: 'Inter', sans-serif;
            background: transparent !important;
        }
        
        h1, h2, h3 {
            font-family: 'Poppins', sans-serif;
            font-weight: 300;
            color: #475569;
            letter-spacing: -0.5px;
            animation: fadeInUp 0.8s ease-out;
        }
        
        /* Dynamic button with enhanced hover effects */
        .stButton > button {
            background: linear-gradient(135deg, #a7f3d0 0%, #f9a8d4 100%) !important;
            color: #475569 !important;
            border-radius: 20px !important;
            padding: 1rem 2.5rem !important;
            font-weight: 500 !important;
            font-size: 1.1rem !important;
            border: none !important;
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1) !important;
            box-shadow: 0 4px 14px rgba(209, 250, 229, 0.3) !important;
            position: relative !important;
            overflow: hidden !important;
            animation: fadeInUp 1s ease-out 0.3s both !important;
        }
        
        .stButton > button::before {
            content: '';
            position: absolute;
            top: 50%;
            left: 50%;
            width: 0;
            height: 0;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.3);
            transform: translate(-50%, -50%);
            transition: width 0.6s, height 0.6s;
        }
        
        .stButton > button:hover::before {
            width: 300px;
            height: 300px;
        }
        
        .stButton > button:hover {
            transform: translateY(-5px) scale(1.02) !important;
            box-shadow: 0 12px 32px rgba(249, 213, 229, 0.5) !important;
            background: linear-gradient(135deg, #86efac 0%, #f472b6 100%) !important;
        }
        
        .stButton > button:active {
            transform: translateY(-2px) scale(0.98) !important;
        }
        
        #MainMenu {visibility: hidden !important; display: none !important;}
        footer {visibility: hidden !important; display: none !important;}
        header {visibility: hidden !important; display: none !important;}
        
        /* Hide Streamlit's automatic page navigation sidebar */
        section[data-testid="stSidebar"] {
            display: none !important;
            visibility: hidden !important;
        }
        
        /* Hide any navigation elements */
        [data-testid="stSidebarNav"] {
            display: none !important;
        }
        
        /* Ensure main content takes full width */
        .main .block-container {
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }
        
        .block-container {
            padding-top: 1rem !important;
            padding-bottom: 2rem !important;
            max-width: 100% !important;
        }
        
        /* Force scrolling - remove ALL height restrictions */
        * {
            max-height: none !important;
        }
        
        html {
            overflow-y: scroll !important;
            height: auto !important;
            max-height: none !important;
        }
        
        body {
            overflow-y: scroll !important;
            height: auto !important;
            max-height: none !important;
        }
        
        [data-testid="stAppViewContainer"] {
            overflow-y: scroll !important;
            height: auto !important;
            max-height: none !important;
            overflow-x: hidden !important;
        }
        
        .main .block-container {
            overflow-y: visible !important;
            height: auto !important;
            max-height: none !important;
            min-height: auto !important;
        }
        
        .stApp {
            overflow-y: scroll !important;
            height: auto !important;
            max-height: none !important;
        }
        
        section[data-testid="stAppViewContainer"] {
            overflow-y: scroll !important;
            height: auto !important;
            max-height: none !important;
        }
        
        /* Remove Streamlit's fixed height constraints */
        div[data-testid="stAppViewContainer"] > div {
            height: auto !important;
            max-height: none !important;
        }
        
        /* Hide Streamlit's sidebar navigation if it appears */
        section[data-testid="stSidebar"] {
            display: none !important;
        }
        
        /* Hide any page navigation */
        .stApp > header {
            display: none !important;
        }
        
        p {
            color: #475569 !important;
            line-height: 1.7 !important;
        }
        
        /* Dynamic feature cards with hover animations */
        .feature-card {
            background: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 2rem;
            margin: 1rem auto;
            max-width: 100%;
            box-shadow: 0 4px 16px rgba(167, 243, 208, 0.2);
            border: 1px solid rgba(167, 243, 208, 0.4);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            animation: fadeInUp 0.6s ease-out both;
            cursor: pointer;
        }
        
        .feature-card:nth-child(1) { animation-delay: 0.1s; }
        .feature-card:nth-child(2) { animation-delay: 0.2s; }
        .feature-card:nth-child(3) { animation-delay: 0.3s; }
        .feature-card:nth-child(4) { animation-delay: 0.4s; }
        .feature-card:nth-child(5) { animation-delay: 0.5s; }
        .feature-card:nth-child(6) { animation-delay: 0.6s; }
        
        .feature-card:hover {
            transform: translateY(-8px) scale(1.02);
            box-shadow: 0 12px 32px rgba(167, 243, 208, 0.35);
            border-color: #f9a8d4;
            background: rgba(255, 255, 255, 0.95);
        }
        
        /* Dynamic about cards */
        .about-card {
            background: rgba(255, 255, 255, 0.85);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 2.5rem;
            margin: 1.5rem auto;
            max-width: 800px;
            box-shadow: 0 4px 16px rgba(167, 243, 208, 0.2);
            border: 1px solid rgba(167, 243, 208, 0.4);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            animation: fadeInUp 0.8s ease-out both;
        }
        
        .about-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 12px 32px rgba(167, 243, 208, 0.3);
            border-color: #86efac;
        }
        
        /* Animated contact links */
        .contact-link {
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            display: inline-block;
            animation: fadeInUp 1s ease-out both;
        }
        
        .contact-link:nth-child(1) { animation-delay: 0.2s; }
        .contact-link:nth-child(2) { animation-delay: 0.4s; }
        .contact-link:nth-child(3) { animation-delay: 0.6s; }
        
        .contact-link:hover {
            transform: translateY(-5px) scale(1.1);
            filter: brightness(1.1);
        }
        
        /* Smooth scroll behavior */
        html {
            scroll-behavior: smooth;
        }
        
        /* Fun cursor effects */
        * {
            cursor: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8" fill="%23a7f3d0" opacity="0.5"/></svg>') 12 12, auto;
        }
        
        a, button {
            cursor: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="%23f9a8d4" opacity="0.6"/></svg>') 12 12, pointer !important;
        }
        
        /* Cursor trail effect */
        body::after {
            content: '';
            position: fixed;
            width: 20px;
            height: 20px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(167, 243, 208, 0.4) 0%, transparent 70%);
            pointer-events: none;
            z-index: 9999;
            transform: translate(-50%, -50%);
            transition: transform 0.1s ease-out;
            display: none;
        }
        
        /* Click ripple effect */
        @keyframes ripple {
            0% {
                transform: scale(0);
                opacity: 1;
            }
            100% {
                transform: scale(4);
                opacity: 0;
            }
        }
        
        .click-ripple {
            position: relative;
            overflow: hidden;
        }
        
        .click-ripple::after {
            content: '';
            position: absolute;
            width: 100px;
            height: 100px;
            border-radius: 50%;
            background: rgba(167, 243, 208, 0.5);
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%) scale(0);
            pointer-events: none;
        }
        
        .click-ripple:active::after {
            animation: ripple 0.6s ease-out;
        }
        
        /* Confetti animation for upload button */
        @keyframes confetti {
            0% {
                transform: translateY(0) rotate(0deg);
                opacity: 1;
            }
            100% {
                transform: translateY(-100px) rotate(360deg);
                opacity: 0;
            }
        }
        
        .confetti {
            position: fixed;
            width: 10px;
            height: 10px;
            background: #a7f3d0;
            position: absolute;
            animation: confetti 1s ease-out forwards;
            pointer-events: none;
            z-index: 10000;
        }
        
        /* Section separators */
        .section-divider {
            height: 3px;
            background: linear-gradient(90deg, transparent, #a7f3d0, #f9a8d4, transparent);
            margin: 4rem 0;
            border-radius: 2px;
            animation: fadeIn 1s ease-out;
        }
        
        /* Animated welcome card */
        .welcome-card {
            animation: fadeInUp 0.8s ease-out, pulse 3s ease-in-out infinite 1s;
        }
        
        /* Floating animation for icons */
        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
        }
        
        .floating {
            animation: float 3s ease-in-out infinite;
        }
    </style>
""", unsafe_allow_html=True)

def main():
    """Main application entry point - Single scrollable page"""
    
        # Header with animation
    st.markdown("""
        <div style="text-align: center; padding: 2rem 0 3rem 0;">
            <h1 style="font-size: 4rem; margin-bottom: 0.5rem; color: #475569; font-weight: 300; letter-spacing: -1px; font-family: 'Poppins', sans-serif; animation: fadeInUp 0.8s ease-out;">
                Resumate
            </h1>
            <p style="font-size: 1.5rem; color: #64748b; margin-top: 0; font-weight: 400; font-family: 'Dancing Script', cursive; animation: fadeInUp 1s ease-out 0.2s both;">
                Your resume's best mate
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # Main content area
    col1, col2, col3 = st.columns([1, 2.5, 1])
    
    with col2:
        # ========== WELCOME SECTION ==========
        st.markdown("""
            <div class="welcome-card" style="background: rgba(255, 255, 255, 0.85); backdrop-filter: blur(10px); 
                        border-radius: 24px; padding: 4rem; margin: 0 auto 3rem auto; max-width: 800px;
                        box-shadow: 0 8px 32px rgba(167, 243, 208, 0.2);
                        border: 1px solid rgba(167, 243, 208, 0.4); text-align: center;">
                <h2 style="color: #334155; margin-bottom: 1.5rem; font-weight: 400; font-size: 2rem; font-family: 'Poppins', sans-serif;">
                    Welcome to Resumate
                </h2>
                <p style="color: #475569; margin-bottom: 2rem; font-size: 1.1rem; line-height: 1.8;">
                    Transform your resume into an ATS-friendly masterpiece. Get instant, 
                    actionable feedback tailored to your target role.
                </p>
                <p style="color: #64748b; font-size: 1rem; margin-bottom: 1.5rem;">
                    Whether you're applying for IT roles, Sales positions, Marketing jobs, 
                    or any other field, Resumate helps you optimize your resume for success.
                </p>
                <p style="color: #16a34a; font-size: 1.2rem; font-weight: 500; margin-bottom: 0; animation: pulse 2s ease-in-out infinite;">
                    Absolutely Free - No Hidden Costs
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Upload Resume Button (centered) with fun click effect
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Add JavaScript for confetti effect
        st.markdown("""
            <script>
                function createConfetti(event) {
                    const colors = ['#a7f3d0', '#f9a8d4', '#86efac', '#f472b6'];
                    const button = event.target;
                    const rect = button.getBoundingClientRect();
                    const x = rect.left + rect.width / 2;
                    const y = rect.top + rect.height / 2;
                    
                    for (let i = 0; i < 20; i++) {
                        const confetti = document.createElement('div');
                        confetti.className = 'confetti';
                        confetti.style.left = x + 'px';
                        confetti.style.top = y + 'px';
                        confetti.style.background = colors[Math.floor(Math.random() * colors.length)];
                        confetti.style.transform = `rotate(${Math.random() * 360}deg)`;
                        confetti.style.animationDelay = Math.random() * 0.3 + 's';
                        document.body.appendChild(confetti);
                        
                        setTimeout(() => confetti.remove(), 1000);
                    }
                }
                
                // Add click listener to upload button
                setTimeout(() => {
                    const buttons = document.querySelectorAll('.stButton > button');
                    buttons.forEach(btn => {
                        if (btn.textContent.includes('Upload Your Resume')) {
                            btn.addEventListener('click', createConfetti);
                            btn.classList.add('click-ripple');
                        }
                    });
                }, 100);
            </script>
        """, unsafe_allow_html=True)
        
        if st.button("Upload Your Resume", use_container_width=True, type="primary", key="upload_main"):
            st.switch_page("pages/3_Upload_Resume.py")
        
        # Section divider
        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        
        # ========== FEATURES SECTION ==========
        st.markdown("""
            <div style="text-align: center; padding: 2rem 0 1rem 0;">
                <h2 style="font-size: 3rem; margin-bottom: 0.5rem; color: #475569; font-weight: 300; letter-spacing: -1px; font-family: 'Poppins', sans-serif; animation: fadeInUp 0.8s ease-out;">
                    Features
                </h2>
            </div>
        """, unsafe_allow_html=True)
        
        # Features grid - centered
        empty_col_left, features_col1, features_col2, empty_col_right = st.columns([0.5, 1, 1, 0.5])
        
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
        
        with features_col1:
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
        
        with features_col2:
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
        
        # Section divider
        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        
        # ========== ABOUT SECTION ==========
        st.markdown("""
            <div style="text-align: center; padding: 2rem 0 1rem 0; max-width: 100%;">
                <h2 style="font-size: 3rem; margin-bottom: 0.5rem; color: #475569; font-weight: 300; letter-spacing: -1px; font-family: 'Poppins', sans-serif; animation: fadeInUp 0.8s ease-out;">
                    About Resumate
                </h2>
            </div>
        """, unsafe_allow_html=True)
        
        # About section
        st.markdown("""
            <div class="about-card">
                <h3 style="color: #334155; font-weight: 500; font-size: 1.5rem; margin-bottom: 1rem; font-family: 'Poppins', sans-serif;">
                    Our Mission
                </h3>
                <p style="color: #475569; line-height: 1.8; font-size: 1rem; margin-bottom: 1.5rem;">
                    Resumate was created to help job seekers optimize their resumes for Applicant Tracking Systems (ATS). 
                    We believe everyone deserves a fair chance at their dream job, and that starts with an ATS-friendly resume.
                </p>
                <p style="color: #475569; line-height: 1.8; font-size: 1rem;">
                    Using advanced NLP, ML embeddings, and role-specific analysis, Resumate provides actionable feedback 
                    that helps you improve your resume's ATS compatibility and increase your chances of landing interviews.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Technology section
        st.markdown("""
            <div class="about-card">
                <h3 style="color: #334155; font-weight: 500; font-size: 1.5rem; margin-bottom: 1rem; font-family: 'Poppins', sans-serif;">
                    Built With
                </h3>
                <p style="color: #475569; line-height: 1.8; font-size: 1rem;">
                    Resumate leverages cutting-edge technologies including Python, Streamlit, NLP libraries, 
                    sentence transformers, and Supabase for a seamless, powerful resume analysis experience.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Section divider
        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        
        # Contact Help and Support section - centered
        st.markdown("""
            <div class="about-card" style="text-align: center; max-width: 800px; margin: 0 auto;">
                <h3 style="color: #334155; font-weight: 500; font-size: 1.5rem; margin-bottom: 1.5rem; font-family: 'Poppins', sans-serif;">
                    Contact Help and Support
                </h3>
                <p style="color: #475569; line-height: 1.8; font-size: 1rem; margin-bottom: 2rem;">
                    Need help? Have questions or feedback? We're here to assist you!
                </p>
                <p style="color: #334155; font-size: 1.1rem; font-weight: 500; margin-bottom: 1rem;">
                    Email me at:
                </p>
                <div style="display: flex; justify-content: center;">
                    <a href="mailto:workanushree14@gmail.com" style="display: inline-block; padding: 0.8rem 2rem; background: linear-gradient(135deg, #a7f3d0 0%, #f9a8d4 100%); color: #475569; text-decoration: none; border-radius: 12px; transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1); font-weight: 500; box-shadow: 0 4px 12px rgba(167, 243, 208, 0.3); font-size: 1rem;">
                        workanushree14@gmail.com
                    </a>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        # Social links section - centered
        st.markdown("""
            <div class="about-card" style="text-align: center; max-width: 800px; margin: 0 auto;">
                <h3 style="color: #334155; font-weight: 500; font-size: 1.5rem; margin-bottom: 1.5rem; font-family: 'Poppins', sans-serif;">
                    Connect With Us
                </h3>
                <p style="color: #475569; line-height: 1.8; font-size: 1rem; margin-bottom: 2rem;">
                    Follow us on social media for updates and more!
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Contact links - GitHub, LinkedIn, and Instagram
        contact_info = [
            {"label": "GitHub", "url": "https://github.com/ANUSHREE1403"},
            {"label": "LinkedIn", "url": "https://www.linkedin.com/in/anushree-mishra-6432401a9/"},
            {"label": "Instagram", "url": "https://instagram.com/annuuu.14"}
        ]
        
        # Center the buttons using empty columns on sides
        col_empty1, col_center, col_empty2 = st.columns([1, 2, 1])
        
        with col_center:
            st.markdown(f"""
                <div style="display: flex; justify-content: center; align-items: center; gap: 1rem; flex-wrap: wrap; margin: 2rem 0;">
                    <a href="{contact_info[0]['url']}" target="_blank" style="display: inline-block; padding: 0.8rem 1.5rem; background: linear-gradient(135deg, #a7f3d0 0%, #f9a8d4 100%); color: #475569; text-decoration: none; border-radius: 12px; transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1); font-weight: 500; box-shadow: 0 4px 12px rgba(167, 243, 208, 0.3);">
                        {contact_info[0]['label']}
                    </a>
                    <a href="{contact_info[1]['url']}" target="_blank" style="display: inline-block; padding: 0.8rem 1.5rem; background: linear-gradient(135deg, #a7f3d0 0%, #f9a8d4 100%); color: #475569; text-decoration: none; border-radius: 12px; transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1); font-weight: 500; box-shadow: 0 4px 12px rgba(167, 243, 208, 0.3);">
                        {contact_info[1]['label']}
                    </a>
                    <a href="{contact_info[2]['url']}" target="_blank" style="display: inline-block; padding: 0.8rem 1.5rem; background: linear-gradient(135deg, #a7f3d0 0%, #f9a8d4 100%); color: #475569; text-decoration: none; border-radius: 12px; transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1); font-weight: 500; box-shadow: 0 4px 12px rgba(167, 243, 208, 0.3);">
                        {contact_info[2]['label']}
                    </a>
                </div>
            """, unsafe_allow_html=True)
        
        
        # Footer
        st.markdown("<br><br><br>", unsafe_allow_html=True)
        st.markdown("""
            <div style="text-align: center; padding: 2rem 0; color: #cbd5e1;">
                <p style="font-size: 0.9rem; font-weight: 300;">
                    Built for better resumes and brighter futures
                </p>
            </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
