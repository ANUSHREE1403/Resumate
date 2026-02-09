"""
Upload Resume Page - Resumate
"""

import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Upload Resume - Resumate",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items=None
)

# Custom CSS with very light mint green and baby pink colors
st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600&family=Inter:wght@300;400;500&family=Dancing+Script:wght@400;500;600&display=swap');
        
        .stApp {
            background: linear-gradient(135deg, #dcfce7 0%, #fce7f3 50%, #dcfce7 100%) !important;
        }
        
        /* Page separator - clear distinction */
        .page-header {
            background: rgba(255, 255, 255, 0.9);
            backdrop-filter: blur(10px);
            border-radius: 24px;
            padding: 3rem;
            margin-bottom: 3rem;
            box-shadow: 0 8px 32px rgba(167, 243, 208, 0.25);
            border: 2px solid rgba(167, 243, 208, 0.5);
        }
        
        /* Fun cursor effects */
        * {
            cursor: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8" fill="%23a7f3d0" opacity="0.5"/></svg>') 12 12, auto;
        }
        
        a, button {
            cursor: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="%23f9a8d4" opacity="0.6"/></svg>') 12 12, pointer !important;
        }
        
        /* Click animation for analyze button */
        @keyframes buttonBounce {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
        
        .stButton > button:active {
            animation: buttonBounce 0.3s ease;
        }
        
        .main {
            font-family: 'Inter', sans-serif;
            background: transparent !important;
        }
        
        .uploadedFile {
            background: rgba(255, 255, 255, 0.9) !important;
            border: 2px dashed #d1fae5 !important;
            border-radius: 20px !important;
            padding: 2rem !important;
            transition: all 0.3s ease !important;
        }
        
        .uploadedFile:hover {
            border-color: #f9d5e5 !important;
            background: rgba(253, 242, 248, 0.5) !important;
        }
        
        /* File uploader - remove all dark colors */
        .stFileUploader > div {
            background: rgba(255, 255, 255, 0.9) !important;
            border: 2px dashed #d1fae5 !important;
            border-radius: 20px !important;
            padding: 2rem !important;
        }
        
        /* File uploader drop zone */
        .stFileUploader > div > div {
            background: rgba(240, 253, 244, 0.5) !important;
            border: 2px dashed #d1fae5 !important;
            border-radius: 16px !important;
            color: #5a6c7d !important;
        }
        
        /* File uploader text */
        .stFileUploader label,
        .stFileUploader p,
        .stFileUploader span {
            color: #64748b !important;
        }
        
        /* File uploader button */
        .stFileUploader button {
            background: linear-gradient(135deg, #d1fae5 0%, #f9d5e5 100%) !important;
            color: #5a6c7d !important;
            border: none !important;
            border-radius: 12px !important;
            padding: 0.6rem 1.2rem !important;
            font-weight: 500 !important;
        }
        
        .stFileUploader button:hover {
            background: linear-gradient(135deg, #a7f3d0 0%, #fbcfe8 100%) !important;
            transform: translateY(-2px) !important;
            box-shadow: 0 4px 12px rgba(249, 213, 229, 0.3) !important;
        }
        
        /* Target all dark backgrounds in file uploader */
        [data-testid="stFileUploader"] > div,
        [data-testid="stFileUploader"] > div > div {
            background: rgba(240, 253, 244, 0.6) !important;
            border-color: #d1fae5 !important;
        }
        
        /* File uploader drag and drop area */
        .stFileUploaderDropzone {
            background: rgba(240, 253, 244, 0.5) !important;
            border: 2px dashed #d1fae5 !important;
            border-radius: 16px !important;
            color: #64748b !important;
        }
        
        /* Remove any dark gray/black backgrounds */
        div[style*="background-color: rgb(38, 39, 48)"],
        div[style*="background-color: #262630"],
        div[style*="background: rgb(38, 39, 48)"],
        div[style*="background: #262630"] {
            background: rgba(240, 253, 244, 0.5) !important;
        }
        
        /* File uploader icon and text colors */
        .stFileUploader svg,
        .stFileUploader path {
            fill: #86efac !important;
        }
        
        /* Make selectbox label more visible */
        .stSelectbox label {
            color: #475569 !important;
            font-weight: 600 !important;
            font-size: 1.1rem !important;
            margin-bottom: 0.8rem !important;
            font-family: 'Poppins', sans-serif !important;
        }
        
        .stSelectbox > div > div {
            background: rgba(255, 255, 255, 0.95) !important;
            border-radius: 16px !important;
            border: 2px solid #86efac !important;
            padding: 0.75rem 1rem !important;
            font-size: 1rem !important;
            color: #475569 !important;
            font-weight: 500 !important;
            min-height: 48px !important;
            box-shadow: 0 2px 8px rgba(167, 243, 208, 0.2) !important;
        }
        
        .stSelectbox > div > div:hover {
            border-color: #f9a8d4 !important;
            box-shadow: 0 4px 16px rgba(249, 168, 212, 0.3) !important;
            background: rgba(253, 242, 248, 0.7) !important;
            transform: translateY(-1px) !important;
        }
        
        /* Selectbox dropdown options */
        [data-baseweb="select"] {
            background: rgba(255, 255, 255, 0.95) !important;
        }
        
        [data-baseweb="popover"] {
            background: rgba(255, 255, 255, 0.98) !important;
            border: 2px solid #d1fae5 !important;
            border-radius: 12px !important;
            box-shadow: 0 8px 24px rgba(167, 243, 208, 0.3) !important;
        }
        
        /* Selectbox option styling */
        [data-baseweb="menu"] li {
            color: #475569 !important;
            font-weight: 500 !important;
            padding: 0.75rem 1rem !important;
        }
        
        [data-baseweb="menu"] li:hover {
            background: rgba(240, 253, 244, 0.8) !important;
            color: #059669 !important;
        }
        
        .stButton > button {
            background: linear-gradient(135deg, #d1fae5 0%, #f9d5e5 100%) !important;
            color: #5a6c7d !important;
            border-radius: 20px !important;
            padding: 1rem 2.5rem !important;
            font-weight: 500 !important;
            font-size: 1.1rem !important;
            border: none !important;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
            box-shadow: 0 4px 14px rgba(209, 250, 229, 0.3) !important;
        }
        
        .stButton > button:hover {
            transform: translateY(-3px) !important;
            box-shadow: 0 8px 24px rgba(249, 213, 229, 0.4) !important;
            background: linear-gradient(135deg, #a7f3d0 0%, #fbcfe8 100%) !important;
        }
        
        .stInfo {
            background: rgba(240, 253, 244, 0.8) !important;
            border-left: 4px solid #86efac !important;
            border-radius: 12px !important;
        }
        
        .stWarning {
            background: rgba(253, 242, 248, 0.8) !important;
            border-left: 4px solid #f9a8d4 !important;
            border-radius: 12px !important;
        }
        
        #MainMenu {visibility: hidden !important; display: none !important;}
        footer {visibility: hidden !important; display: none !important;}
        header {visibility: hidden !important; display: none !important;}
        
        /* Hide Streamlit's automatic page navigation sidebar */
        section[data-testid="stSidebar"] {
            display: none !important;
            visibility: hidden !important;
        }
        
        [data-testid="stSidebarNav"] {
            display: none !important;
        }
        
        .block-container {
            padding-top: 2rem !important;
            padding-bottom: 2rem !important;
        }
        
        /* Ensure page is scrollable */
        html, body, [data-testid="stAppViewContainer"] {
            overflow-y: auto !important;
            overflow-x: hidden !important;
            height: auto !important;
            max-height: none !important;
        }
        
        .main .block-container {
            overflow-y: visible !important;
            height: auto !important;
            max-height: none !important;
        }
        
        .stApp {
            overflow-y: auto !important;
            height: auto !important;
            max-height: none !important;
        }
        
        section[data-testid="stAppViewContainer"] {
            overflow-y: auto !important;
            height: auto !important;
            max-height: none !important;
        }
        
        /* Comprehensive override for all dark Streamlit elements */
        [data-testid="stFileUploader"] {
            background: rgba(240, 253, 244, 0.5) !important;
            border: 2px dashed #d1fae5 !important;
            border-radius: 20px !important;
        }
        
        [data-testid="stFileUploader"] > div {
            background: rgba(240, 253, 244, 0.5) !important;
        }
        
        [data-testid="stFileUploader"] > div > div {
            background: rgba(240, 253, 244, 0.5) !important;
            border-color: #d1fae5 !important;
        }
        
        /* Override any element with dark background */
        * {
            --background-color: rgba(240, 253, 244, 0.5) !important;
        }
        
        /* Target Streamlit's default dark theme elements */
        section[data-testid="stFileUploader"] > div,
        section[data-testid="stFileUploader"] > div > div,
        section[data-testid="stFileUploader"] > div > div > div {
            background-color: rgba(240, 253, 244, 0.5) !important;
            background: rgba(240, 253, 244, 0.5) !important;
        }
        
        /* File uploader text content */
        [data-testid="stFileUploader"] * {
            color: #64748b !important;
        }
        
        /* File uploader buttons - override dark button styles */
        [data-testid="stFileUploader"] button,
        [data-testid="stFileUploader"] button[type="button"] {
            background: linear-gradient(135deg, #d1fae5 0%, #f9d5e5 100%) !important;
            background-color: #d1fae5 !important;
            color: #5a6c7d !important;
            border: none !important;
            border-radius: 12px !important;
            padding: 0.6rem 1.2rem !important;
            font-weight: 500 !important;
        }
        
        [data-testid="stFileUploader"] button:hover {
            background: linear-gradient(135deg, #a7f3d0 0%, #fbcfe8 100%) !important;
            background-color: #a7f3d0 !important;
        }
        
        /* Remove any inline styles that might be dark */
        div[style*="rgb(38"] {
            background: rgba(240, 253, 244, 0.5) !important;
        }
    </style>
""", unsafe_allow_html=True)

def main():
    # Header with clear page separation
    st.markdown("""
        <div class="page-header" style="text-align: center;">
            <h1 style="font-size: 4rem; margin-bottom: 0.5rem; color: #475569; font-weight: 300; letter-spacing: -1px; font-family: 'Poppins', sans-serif;">
                Resumate
            </h1>
            <p style="font-size: 1.5rem; color: #64748b; margin-top: 0; font-weight: 400; font-family: 'Dancing Script', cursive;">
                Your resume's best mate
            </p>
            <div style="margin-top: 2rem; padding-top: 2rem; border-top: 2px solid rgba(167, 243, 208, 0.3);">
                <p style="color: #475569; font-size: 1.1rem; font-weight: 500;">
                    Upload & Analyze Your Resume
                </p>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Main content area
    col1, col2, col3 = st.columns([1, 2.5, 1])
    
    with col2:
        # Welcome card with more spacing
        st.markdown("""
            <div style="background: rgba(255, 255, 255, 0.85); backdrop-filter: blur(10px); 
                        border-radius: 24px; padding: 3.5rem; margin-bottom: 3rem;
                        box-shadow: 0 8px 32px rgba(167, 243, 208, 0.2);
                        border: 2px solid rgba(167, 243, 208, 0.4); text-align: center;">
                <h2 style="color: #334155; margin-bottom: 1rem; font-weight: 400; font-size: 1.8rem; font-family: 'Poppins', sans-serif;">
                    Let's make your resume ATS-friendly
                </h2>
                <p style="color: #475569; margin-bottom: 1.5rem; font-size: 1.05rem; line-height: 1.8;">
                    Upload your resume and get instant, actionable feedback
                </p>
                <p style="color: #64748b; font-size: 0.9rem; margin-bottom: 0;">
                    Supports IT roles, Sales, Marketing, Product Management, and more!
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Upload section
        st.markdown("<br>", unsafe_allow_html=True)
        uploaded_file = st.file_uploader(
            "Upload your resume",
            type=['pdf', 'docx'],
            help="Supported formats: PDF, DOCX"
        )
        
        # Role selection
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        try:
            import sys
            from pathlib import Path
            sys.path.append(str(Path(__file__).parent.parent.parent))
            from src.scoring.role_loader import RoleLoader
            
            role_loader = RoleLoader()
            role_options = role_loader.get_role_display_names()
            
            role_selected = st.selectbox(
                "Select a role (optional)",
                role_options,
                help="Choose a specific role for targeted analysis, or select 'General ATS Check' for a general review"
            )
        except Exception as e:
            st.warning(f"Could not load all roles: {str(e)}")
            role_selected = st.selectbox(
                "Select a role (optional)",
                ["General ATS Check", "Backend Developer", "Data Analyst", "Data Scientist", 
                 "Frontend Developer", "Sales Representative", "Software Engineer"],
                help="Skip this for a general ATS check"
            )
        
        # Analyze button with fun click effect
        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Add JavaScript for button click animation
        st.markdown("""
            <script>
                function createButtonConfetti(event) {
                    const colors = ['#a7f3d0', '#f9a8d4', '#86efac', '#f472b6'];
                    const button = event.target;
                    const rect = button.getBoundingClientRect();
                    const x = rect.left + rect.width / 2;
                    const y = rect.top + rect.height / 2;
                    
                    for (let i = 0; i < 15; i++) {
                        const confetti = document.createElement('div');
                        confetti.style.position = 'fixed';
                        confetti.style.width = '8px';
                        confetti.style.height = '8px';
                        confetti.style.borderRadius = '50%';
                        confetti.style.background = colors[Math.floor(Math.random() * colors.length)];
                        confetti.style.left = x + 'px';
                        confetti.style.top = y + 'px';
                        confetti.style.pointerEvents = 'none';
                        confetti.style.zIndex = '10000';
                        confetti.style.animation = 'confettiFall 0.8s ease-out forwards';
                        document.body.appendChild(confetti);
                        
                        setTimeout(() => confetti.remove(), 800);
                    }
                }
                
                @keyframes confettiFall {
                    0% {
                        transform: translateY(0) rotate(0deg);
                        opacity: 1;
                    }
                    100% {
                        transform: translateY(100px) rotate(360deg);
                        opacity: 0;
                    }
                }
                
                setTimeout(() => {
                    const buttons = document.querySelectorAll('.stButton > button');
                    buttons.forEach(btn => {
                        if (btn.textContent.includes('Analyze')) {
                            btn.addEventListener('click', createButtonConfetti);
                        }
                    });
                }, 100);
            </script>
            <style>
                @keyframes confettiFall {
                    0% {
                        transform: translateY(0) rotate(0deg);
                        opacity: 1;
                    }
                    100% {
                        transform: translateY(100px) rotate(360deg);
                        opacity: 0;
                    }
                }
            </style>
        """, unsafe_allow_html=True)
        
        analyze_button = st.button(
            "Analyze My Resume",
            use_container_width=True,
            type="primary",
            key="analyze_resume"
        )
        
        if analyze_button:
            if uploaded_file is not None:
                # Phase 2: Parse the resume
                with st.spinner("Parsing your resume..."):
                    try:
                        import sys
                        from pathlib import Path
                        sys.path.append(str(Path(__file__).parent.parent.parent))
                        from src.parsing.parser import ResumeParser
                        
                        # Read file content
                        file_bytes = uploaded_file.read()
                        
                        # Parse resume
                        parser = ResumeParser()
                        parsed_data = parser.parse(file_bytes, uploaded_file.name)
                        
                        # Show parsing results
                        st.success("Resume parsed successfully!")
                        
                        # Display parsed information
                        with st.expander("View Parsed Resume Content", expanded=False):
                            st.write(f"**File:** {uploaded_file.name}")
                            st.write(f"**Format:** {parsed_data['metadata']['format'].upper()}")
                            st.write(f"**Word Count:** {parsed_data['metadata'].get('word_count', 'N/A')}")
                            
                            # Show sections found
                            if parsed_data['sections']:
                                st.write("**Sections Identified:**")
                                for section_name, section_content in parsed_data['sections'].items():
                                    st.write(f"**{section_name.title()}:**")
                                    st.text(section_content[:200] + "..." if len(section_content) > 200 else section_content)
                                    st.write("---")
                            else:
                                st.info("No sections automatically identified. Full text extracted.")
                            
                            # Show full text (truncated)
                            st.write("**Full Text (first 500 characters):**")
                            st.text(parsed_data['text'][:500] + "..." if len(parsed_data['text']) > 500 else parsed_data['text'])
                        
                        # Store in session state for next phases
                        st.session_state['parsed_resume'] = parsed_data
                        st.session_state['role_selected'] = role_selected
                        
                        st.info("Phase 2 Complete! Resume parsed. Phase 3-4 (Scoring) coming next!")
                        
                    except ImportError as e:
                        st.error(f"Missing Required Library: {str(e)}")
                        st.info("Please install the required dependencies by running: `pip install -r requirements.txt`")
                        st.exception(e)
                    except Exception as e:
                        st.error(f"Error parsing resume: {str(e)}")
                        st.exception(e)
            else:
                st.warning("Please upload a resume file first!")
    
    # Back to home button
    st.markdown("<br><br>", unsafe_allow_html=True)
    if st.button("← Back to Home", use_container_width=True):
        st.switch_page("main.py")

if __name__ == "__main__":
    main()
