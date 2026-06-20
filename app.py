import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Create Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")

# Set Page Config
st.set_page_config(
    page_title="AI Resume & Portfolio Builder",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern look
st.markdown("""
<style>
    /* Styling the main container */
    .main {
        background-color: #fcfcfc;
    }
    
    /* Document/Paper display styling */
    .resume-paper {
        background-color: #ffffff;
        padding: 40px;
        border-radius: 8px;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1), 0 2px 4px -1px rgba(0,0,0,0.06);
        border: 1px solid #e5e7eb;
        font-family: 'Inter', system-ui, sans-serif;
        color: #1f2937;
        margin-top: 20px;
        margin-bottom: 40px;
    }
    .resume-header {
        border-bottom: 2px solid #2563eb;
        padding-bottom: 20px;
        margin-bottom: 20px;
    }
    .resume-name {
        font-size: 28px;
        font-weight: 800;
        color: #1e3a8a;
        margin: 0;
        letter-spacing: -0.025em;
    }
    .resume-contact {
        font-size: 14px;
        color: #4b5563;
        margin-top: 8px;
    }
    .section-title {
        font-size: 18px;
        font-weight: 700;
        color: #1e3a8a;
        margin-top: 24px;
        margin-bottom: 12px;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        border-bottom: 1px solid #e5e7eb;
        padding-bottom: 6px;
    }
    .bullet-point {
        margin-bottom: 6px;
        line-height: 1.6;
    }
    .stButton > button {
        border-radius: 6px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://images.unsplash.com/photo-1586281380349-632531db7ed4?auto=format&fit=crop&q=80&w=400", use_container_width=True)
    st.title("📄 AI Builder Settings")
    st.write("Customize your layout, color theme, and template to output the perfect resume or portfolio site.")
    
    theme = st.selectbox(
        "Select Color Palette",
        ["Corporate Blue", "Emerald Green", "Slate Professional", "Warm Amber"]
    )
    
    layout_style = st.radio(
        "Font Alignment",
        ["Standard Sans-Serif", "Classic Serif", "Modern Monospace"]
    )
    
    st.divider()
    st.markdown("### How to use:")
    st.markdown("""
    1. Fill out your details in the forms.
    2. Choose a tailored template styling.
    3. Click **Generate Resume** to view production preview.
    4. Download or print directly.
    """)

# Main Content Area
st.title("📄 AI Resume & Portfolio Builder")
st.caption("Build elegant, ATS-scannable CVs & developer portfolios using Streamlit frontend and automated formatting engines.")

# Form initialization with session_state for clearing
if "form_cleared" not in st.session_state:
    st.session_state.form_cleared = False

# Manage fields inside dictionary to support clear state
fields = ["name", "email", "phone", "education", "skills", "projects", "experience"]
for field in fields:
    if f"val_{field}" not in st.session_state:
        st.session_state[f"val_{field}"] = ""

# Layout: Split form inputs into tabs
tab1, tab2 = st.tabs(["👤 Personal & Competence Details", "💼 Projects & History"])

with tab1:
    st.subheader("Contact Information")
    col1, col2 = st.columns(2)
    with col1:
        name_val = st.text_input("Full Name", value=st.session_state.val_name, placeholder="Jane Doe")
    with col2:
        email_val = st.text_input("Email Address", value=st.session_state.val_email, placeholder="jane.doe@example.com")
    
    phone_val = st.text_input("Phone Number", value=st.session_state.val_phone, placeholder="+1 (555) 123-4567")
    
    st.subheader("Core Capabilities")
    skills_val = st.text_area(
        "Technical Skills & Core Compentencies",
        value=st.session_state.val_skills,
        placeholder="Python, Streamlit, React, JavaScript, SQL, AWS, LLMs, Git",
        help="Separate skills with commas, or enter them in a structured bulleted format."
    )

with tab2:
    st.subheader("Academic Credentials")
    education_val = st.text_area(
        "Education Summary",
        value=st.session_state.val_education,
        placeholder="B.S. in Computer Science — Stanford University (2020 - 2024)\nActivities: Tech Lead at AI Dev Club, 3.8 GPA",
        height=100
    )
    
    st.subheader("Work Experience")
    experience_val = st.text_area(
        "Professional Experience",
        value=st.session_state.val_experience,
        placeholder="Junior Developer - AI Works (May 2023 - Present)\n- Developed conversational widgets and chat interfaces for 5 enterprise applications.\n- Restructured database queries, reducing payload latency by 40%.\n\nSoftware Intern - CodeLabs (2022 - 2023)\n- Engineered testing environments, securing 98% code coverage.",
        height=160
    )
    
    st.subheader("Portfolio & Featured Projects")
    projects_val = st.text_area(
        "Projects Details",
        value=st.session_state.val_projects,
        placeholder="Project 1: AutoResume App\n- Built an AI Resume generator pulling credentials from LinkedIn profiles.\n- Developed custom-styled templates using Markdown outputs.\n\nProject 2: Data Dashboard\n- Created visual analytics charts with Streamlit & Plotly.",
        height=130
    )

# Save actual values to state (so they persist across tab switches)
st.session_state.val_name = name_val
st.session_state.val_email = email_val
st.session_state.val_phone = phone_val
st.session_state.val_skills = skills_val
st.session_state.val_education = education_val
st.session_state.val_experience = experience_val
st.session_state.val_projects = projects_val

# Button actions row
btn_col1, btn_col2, _ = st.columns([1, 1, 4])

with btn_col1:
    generate = st.button("✨ Generate Resume", type="primary", use_container_width=True)

with btn_col2:
    clear = st.button("🗑️ Clear Form", use_container_width=True)

# Handle Clear Operation
if clear:
    for field in fields:
        st.session_state[f"val_{field}"] = ""
    st.success("Form cleared successfully! Re-filling placeholders...")
    st.rerun()

# Apply Theme Mapping
theme_color = "#2563eb" # Default Corporate Blue
if theme == "Emerald Green":
    theme_color = "#10b981"
elif theme == "Slate Professional":
    theme_color = "#475569"
elif theme == "Warm Amber":
    theme_color = "#f59e0b"

font_family = "Inter, sans-serif"
if layout_style == "Classic Serif":
    font_family = "Georgia, serif"
elif layout_style == "Modern Monospace":
    font_family = "'Courier New', Courier, monospace"

# Handle Resume Generation & Display
if generate:
    if not name_val or not email_val:
        st.error("❌ Required Information Missing! Please make sure you have entered your Full Name and Email Address in Tab 1.")
    else:
        st.success("🎉 Your Resume has been compiled successfully below!")
        st.balloons()
        # Generate AI Resume Content
prompt = f"""
    Create a professional ATS-friendly resume.

    Name: {name_val}
    Email: {email_val}
    Phone: {phone_val}

    Education:
    {education_val}

    Skills:
    {skills_val}

    Experience:
    {experience_val}

    Projects:
    {projects_val}

    Write the resume in professional format with:
    1. Professional Summary
    2. Skills
    3. Education
    4. Experience
    5. Projects
    """
response = model.generate_content(prompt)
ai_resume = response.text
        
        
        # Resume Document Rendering in HTML
html_code = f"""
        <div class="resume-paper" style="font-family: {font_family};">
            <div class="resume-header" style="border-bottom-color: {theme_color};">
                <div class="resume-name" style="color: {theme_color};">{name_val}</div>
                <div class="resume-contact">
                    📧 {email_val} &nbsp;|&nbsp; 📱 {phone_val if phone_val else 'No phone provided'}
                </div>
            </div>
            
            {f'<div class="section-title" style="color: {theme_color}; border-bottom-color: {theme_color}30;">Capabilities & Skills</div><div class="bullet-point" style="white-space: pre-line;">{skills_val}</div>' if skills_val else ''}
            
            {f'<div class="section-title" style="color: {theme_color}; border-bottom-color: {theme_color}30;">Education</div><div class="bullet-point" style="white-space: pre-line;">{education_val}</div>' if education_val else ''}
            
            {f'<div class="section-title" style="color: {theme_color}; border-bottom-color: {theme_color}30;">Work Experience</div><div class="bullet-point" style="white-space: pre-line;">{experience_val}</div>' if experience_val else ''}
            
            {f'<div class="section-title" style="color: {theme_color}; border-bottom-color: {theme_color}30;">Projects & Portfolio</div><div class="bullet-point" style="white-space: pre-line;">{projects_val}</div>' if projects_val else ''}
        </div>
        """
st.markdown(html_code, unsafe_allow_html=True)
st.download_button(
    label="📥 Download Resume",
    data=html_code,
    file_name="resume.html",
    mime="text/html"
)
st.info("💡 Protip: To save this resume as a PDF, use the browser print action (Ctrl+P / Cmd+P) and choose 'Save as PDF'.")
