import streamlit as st
import re
import time

# --- Page Configuration ---
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- Custom CSS for Ultra Modern UI (Taskade-inspired) ---
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main background - Dark with gradient */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        background-attachment: fixed;
    }
    
    /* Remove default padding */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Navigation Bar - Enhanced */
    .top-nav {
        background: linear-gradient(135deg, rgba(15, 12, 41, 0.98) 0%, rgba(30, 27, 75, 0.95) 100%);
        backdrop-filter: blur(30px);
        border-bottom: 2px solid;
        border-image: linear-gradient(90deg, #a78bfa 0%, #ec4899 50%, #a78bfa 100%) 1;
        padding: 1.2rem 2rem;
        margin: -2rem -2rem 2rem -2rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        position: relative;
        overflow: hidden;
    }
    
    .top-nav::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(167, 139, 250, 0.1), transparent);
        animation: navShimmer 3s infinite;
    }
    
    @keyframes navShimmer {
        0% { left: -100%; }
        100% { left: 200%; }
    }
    
    .nav-brand {
        display: flex;
        align-items: center;
        gap: 1rem;
        position: relative;
        z-index: 1;
    }
    
    .brand-logo {
        width: 50px;
        height: 50px;
        background: linear-gradient(135deg, #7c3aed 0%, #a855f7 50%, #ec4899 100%);
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.8rem;
        box-shadow: 0 8px 25px rgba(124, 58, 237, 0.5);
        position: relative;
        animation: logoPulse 2s ease-in-out infinite;
    }
    
    @keyframes logoPulse {
        0%, 100% { transform: scale(1); box-shadow: 0 8px 25px rgba(124, 58, 237, 0.5); }
        50% { transform: scale(1.05); box-shadow: 0 12px 35px rgba(124, 58, 237, 0.7); }
    }
    
    .brand-logo::before {
        content: '';
        position: absolute;
        inset: -2px;
        border-radius: 14px;
        padding: 2px;
        background: linear-gradient(45deg, #a78bfa, #ec4899, #7c3aed);
        -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
        -webkit-mask-composite: xor;
        mask-composite: exclude;
        animation: rotateBorder 3s linear infinite;
    }
    
    @keyframes rotateBorder {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    .brand-name {
        font-size: 1.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #ffffff 0%, #e0e7ff 50%, #ddd6fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        letter-spacing: -1px;
        text-shadow: 0 0 30px rgba(167, 139, 250, 0.5);
    }
    
    .brand-tagline {
        font-size: 0.75rem;
        color: #a78bfa;
        font-weight: 500;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-top: -5px;
    }
    
    .nav-stats {
        display: flex;
        align-items: center;
        gap: 2rem;
        color: #c4b5fd;
        font-size: 0.85rem;
        position: relative;
        z-index: 1;
    }
    
    .nav-stat-item {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.5rem 1rem;
        background: rgba(167, 139, 250, 0.1);
        border-radius: 10px;
        border: 1px solid rgba(167, 139, 250, 0.2);
        transition: all 0.3s;
    }
    
    .nav-stat-item:hover {
        background: rgba(167, 139, 250, 0.2);
        transform: translateY(-2px);
    }
    
    .nav-stat-icon {
        font-size: 1.2rem;
    }
    
    .nav-stat-value {
        font-weight: 700;
        color: white;
    }
    
    .nav-buttons {
        display: flex;
        gap: 0.75rem;
        position: relative;
        z-index: 1;
    }
    
    .nav-btn {
        padding: 0.5rem 1.5rem;
        border-radius: 8px;
        border: 1px solid rgba(167, 139, 250, 0.3);
        background: transparent;
        color: #a78bfa;
        font-weight: 500;
        cursor: pointer;
        transition: all 0.3s;
    }
    
    .nav-btn-primary {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        border: none;
        color: white;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
    }
    
    /* Hero Section */
    .hero-section {
        text-align: center;
        padding: 4rem 2rem 3rem 2rem;
        position: relative;
    }
    
    .hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        background: rgba(167, 139, 250, 0.15);
        border: 1px solid rgba(167, 139, 250, 0.3);
        padding: 0.5rem 1.5rem;
        border-radius: 50px;
        color: #c4b5fd;
        font-size: 0.9rem;
        font-weight: 500;
        margin-bottom: 2rem;
        animation: fadeInDown 0.8s ease;
    }
    
    .hero-title {
        font-size: 5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #ffffff 0%, #e0e7ff 50%, #ddd6fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 1rem;
        line-height: 1.1;
        animation: fadeInUp 0.8s ease;
        letter-spacing: -3px;
    }
    
    .hero-subtitle {
        font-size: 1.5rem;
        color: #c4b5fd;
        font-weight: 400;
        margin-bottom: 2rem;
        animation: fadeInUp 1s ease;
    }
    
    /* Feature Pills */
    .feature-pills {
        display: flex;
        justify-content: center;
        gap: 1rem;
        margin: 3rem 0;
        flex-wrap: wrap;
    }
    
    .feature-pill {
        background: rgba(167, 139, 250, 0.1);
        border: 1px solid rgba(167, 139, 250, 0.2);
        padding: 1rem 2rem;
        border-radius: 15px;
        color: white;
        display: flex;
        align-items: center;
        gap: 0.75rem;
        transition: all 0.3s;
        cursor: pointer;
        backdrop-filter: blur(10px);
    }
    
    .feature-pill:hover {
        background: rgba(167, 139, 250, 0.2);
        transform: translateY(-2px);
        border-color: rgba(167, 139, 250, 0.4);
    }
    
    .feature-icon {
        font-size: 1.5rem;
    }
    
    .feature-label {
        font-weight: 600;
        font-size: 1rem;
    }
    
    /* Card Styling */
    .glass-card {
        background: rgba(30, 27, 75, 0.6);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(167, 139, 250, 0.2);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        transition: all 0.3s;
    }
    
    .glass-card:hover {
        border-color: rgba(167, 139, 250, 0.4);
        box-shadow: 0 12px 48px rgba(167, 139, 250, 0.2);
    }
    
    /* Card Headers */
    .card-header {
        display: flex;
        align-items: center;
        gap: 1rem;
        margin-bottom: 1.5rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid rgba(167, 139, 250, 0.2);
    }
    
    .card-icon {
        width: 45px;
        height: 45px;
        background: linear-gradient(135deg, #a78bfa 0%, #7c3aed 100%);
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
    }
    
    .card-title {
        font-size: 1.4rem;
        font-weight: 700;
        color: white;
    }
    
    .card-subtitle {
        font-size: 0.9rem;
        color: #c4b5fd;
        font-weight: 400;
    }
    
    /* Text Areas */
    .stTextArea textarea {
        background: rgba(15, 23, 42, 0.8) !important;
        color: white !important;
        border: 2px solid rgba(167, 139, 250, 0.2) !important;
        border-radius: 15px !important;
        font-size: 0.95rem !important;
        line-height: 1.6 !important;
        transition: all 0.3s !important;
    }
    
    .stTextArea textarea:focus {
        border-color: rgba(167, 139, 250, 0.5) !important;
        box-shadow: 0 0 0 3px rgba(167, 139, 250, 0.1) !important;
    }
    
    .stTextArea textarea::placeholder {
        color: rgba(196, 181, 253, 0.4) !important;
    }
    
    /* File Uploader */
    [data-testid="stFileUploader"] {
        background: rgba(167, 139, 250, 0.05);
        border: 2px dashed rgba(167, 139, 250, 0.3);
        border-radius: 15px;
        padding: 2rem;
        transition: all 0.3s;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: rgba(167, 139, 250, 0.5);
        background: rgba(167, 139, 250, 0.1);
    }
    
    [data-testid="stFileUploader"] label {
        color: white !important;
        font-weight: 600 !important;
    }
    
    /* Buttons */
    .stButton button {
        background: linear-gradient(135deg, #7c3aed 0%, #a855f7 50%, #ec4899 100%) !important;
        color: white !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 15px !important;
        padding: 1rem 3rem !important;
        font-size: 1.1rem !important;
        box-shadow: 0 8px 25px rgba(124, 58, 237, 0.4) !important;
        transition: all 0.3s !important;
        letter-spacing: 0.5px !important;
    }
    
    .stButton button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 12px 35px rgba(124, 58, 237, 0.6) !important;
    }
    
    /* Score Display */
    .score-container {
        background: linear-gradient(135deg, rgba(124, 58, 237, 0.2) 0%, rgba(236, 72, 153, 0.2) 100%);
        border: 2px solid rgba(167, 139, 250, 0.3);
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    
    .score-container::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(167, 139, 250, 0.1) 0%, transparent 70%);
        animation: pulse 3s infinite;
    }
    
    .score-value {
        font-size: 5rem;
        font-weight: 900;
        background: linear-gradient(135deg, #a78bfa 0%, #ec4899 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        position: relative;
        z-index: 1;
    }
    
    .score-label {
        font-size: 1.2rem;
        color: #c4b5fd;
        font-weight: 600;
        margin-top: 0.5rem;
    }
    
    /* Stars */
    .star-rating {
        display: flex;
        justify-content: center;
        gap: 0.3rem;
        margin-top: 1rem;
        font-size: 1.8rem;
    }
    
    /* Progress Bar */
    .stProgress > div > div {
        background: linear-gradient(90deg, #7c3aed 0%, #ec4899 100%) !important;
        border-radius: 10px !important;
        height: 12px !important;
    }
    
    .stProgress > div {
        background: rgba(167, 139, 250, 0.1) !important;
        border-radius: 10px !important;
    }
    
    /* Status Badges */
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.75rem 1.5rem;
        border-radius: 50px;
        font-weight: 700;
        font-size: 0.95rem;
        margin: 1rem 0;
        animation: slideInUp 0.5s ease;
    }
    
    .status-excellent {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
    }
    
    .status-good {
        background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
        box-shadow: 0 4px 15px rgba(245, 158, 11, 0.3);
    }
    
    .status-needs-work {
        background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
        box-shadow: 0 4px 15px rgba(239, 68, 68, 0.3);
    }
    
    /* Insights */
    .insight-card {
        background: rgba(30, 27, 75, 0.5);
        border-left: 4px solid;
        border-radius: 12px;
        padding: 1.25rem;
        margin: 0.75rem 0;
        display: flex;
        align-items: start;
        gap: 1rem;
        transition: all 0.3s;
        animation: fadeIn 0.5s ease;
    }
    
    .insight-card:hover {
        transform: translateX(5px);
        background: rgba(30, 27, 75, 0.7);
    }
    
    .insight-error {
        border-color: #ef4444;
        background: rgba(239, 68, 68, 0.1);
    }
    
    .insight-warning {
        border-color: #f59e0b;
        background: rgba(245, 158, 11, 0.1);
    }
    
    .insight-success {
        border-color: #10b981;
        background: rgba(16, 185, 129, 0.1);
    }
    
    .insight-icon {
        font-size: 1.5rem;
        flex-shrink: 0;
    }
    
    .insight-text {
        color: #e5e7eb;
        font-size: 0.95rem;
        line-height: 1.6;
    }
    
    /* Match Results */
    .match-hero {
        background: linear-gradient(135deg, #7c3aed 0%, #ec4899 100%);
        border-radius: 25px;
        padding: 4rem 2rem;
        text-align: center;
        box-shadow: 0 15px 50px rgba(124, 58, 237, 0.4);
        margin: 2rem 0;
        position: relative;
        overflow: hidden;
    }
    
    .match-hero::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: radial-gradient(circle at 20% 50%, rgba(255, 255, 255, 0.1) 0%, transparent 50%);
        animation: shimmer 3s infinite;
    }
    
    .match-percentage {
        font-size: 7rem;
        font-weight: 900;
        color: white;
        text-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
        position: relative;
        z-index: 1;
    }
    
    .match-title {
        font-size: 2rem;
        font-weight: 700;
        color: white;
        margin: 1rem 0;
    }
    
    .match-subtitle {
        font-size: 1.2rem;
        color: rgba(255, 255, 255, 0.9);
    }
    
    /* Skill Pills */
    .skill-pill {
        display: inline-block;
        background: rgba(167, 139, 250, 0.15);
        border: 1px solid rgba(167, 139, 250, 0.3);
        color: #e0e7ff;
        padding: 0.6rem 1.2rem;
        border-radius: 50px;
        margin: 0.4rem;
        font-size: 0.9rem;
        font-weight: 600;
        transition: all 0.3s;
    }
    
    .skill-pill:hover {
        background: rgba(167, 139, 250, 0.25);
        transform: scale(1.05);
    }
    
    .skill-matched {
        background: rgba(16, 185, 129, 0.15);
        border-color: rgba(16, 185, 129, 0.3);
        color: #6ee7b7;
    }
    
    .skill-missing {
        background: rgba(239, 68, 68, 0.15);
        border-color: rgba(239, 68, 68, 0.3);
        color: #fca5a5;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 3.5rem !important;
        font-weight: 900 !important;
        background: linear-gradient(135deg, #a78bfa 0%, #ec4899 100%);
        -webkit-background-clip: text !important;
        -webkit-text-fill-color: transparent !important;
        background-clip: text !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #c4b5fd !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
    }
    
    /* Success/Warning/Error Boxes */
    .stSuccess, .stWarning, .stError, .stInfo {
        background: rgba(30, 27, 75, 0.6) !important;
        border-radius: 12px !important;
        border-left: 4px solid !important;
        backdrop-filter: blur(10px) !important;
        padding: 1rem !important;
        color: white !important;
    }
    
    .stSuccess {
        border-color: #10b981 !important;
    }
    
    .stWarning {
        border-color: #f59e0b !important;
    }
    
    .stError {
        border-color: #ef4444 !important;
    }
    
    .stInfo {
        border-color: #3b82f6 !important;
    }
    
    /* Headers */
    h1, h2, h3, h4, h5, h6 {
        color: white !important;
        font-weight: 700 !important;
    }
    
    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes pulse {
        0%, 100% {
            transform: rotate(0deg) scale(1);
        }
        50% {
            transform: rotate(180deg) scale(1.1);
        }
    }
    
    @keyframes shimmer {
        0% {
            transform: translateX(-100%);
        }
        100% {
            transform: translateX(100%);
        }
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# --- SKILLS DATABASE ---
SKILLS_DB = [
    'python', 'java', 'c++', 'javascript', 'html', 'css', 'react', 'angular', 'vue',
    'nodejs', 'express.js', 'django', 'flask', 'ruby', 'rails', 'php', 'laravel',
    'sql', 'mysql', 'postgresql', 'mongodb', 'nosql', 'git', 'github', 'gitlab',
    'docker', 'kubernetes', 'aws', 'azure', 'gcp', 'terraform', 'ansible', 'jenkins',
    'ci/cd', 'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'keras',
    'scikit-learn', 'pandas', 'numpy', 'matplotlib', 'seaborn', 'nlp',
    'natural language processing', 'computer vision', 'opencv', 'data analysis',
    'data science', 'statistics', 'agile', 'scrum', 'jira', 'figma', 'adobe xd',
    'sketch', 'rest api', 'graphql', 'microservices', 'big data', 'hadoop', 'spark',
    'kafka', 'data visualization', 'tableau', 'power bi', 'linux', 'unix',
    'shell scripting', 'cybersecurity', 'tailwind css', 'swift', 'kotlin', 'typescript',
    'next.js', 'sass', 'redux', 'webpack', 'babel', 'elasticsearch', 'redis'
]

# --- ACTION VERBS ---
ACTION_VERBS = [
    'managed', 'led', 'developed', 'created', 'implemented', 'achieved', 'increased',
    'decreased', 'optimized', 'negotiated', 'streamlined', 'trained', 'mentored',
    'coordinated', 'delivered', 'automated', 'designed', 'built', 'analyzed',
    'researched', 'solved', 'presented', 'published', 'authored', 'spearheaded'
]

# --- HELPER FUNCTIONS ---

def extract_text_from_file(uploaded_file):
    """Extract text from uploaded file"""
    try:
        if uploaded_file.type == "text/plain":
            return uploaded_file.read().decode('utf-8')
        elif uploaded_file.type == "application/pdf":
            try:
                import pdfplumber
                text = ""
                with pdfplumber.open(uploaded_file) as pdf:
                    for page in pdf.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"
                return text
            except ImportError:
                st.error("⚠️ pdfplumber not installed. Install: pip install pdfplumber")
                return None
        else:
            return uploaded_file.read().decode('utf-8')
    except Exception as e:
        st.error(f"❌ Error reading file: {e}")
        return None

def extract_skills(text):
    """Extract skills from text"""
    lower_text = text.lower()
    found_skills = set()
    
    words = re.findall(r'\b[\w+]+\b', lower_text)
    for word in words:
        if word in SKILLS_DB:
            found_skills.add(word)
    
    for skill in SKILLS_DB:
        if ' ' in skill and skill in lower_text:
            found_skills.add(skill)
    
    return found_skills

def analyze_resume_quality(resume_text):
    """Analyze resume quality"""
    score = 0
    insights = []
    lower_text = resume_text.lower()
    word_count = len(re.findall(r'\w+', lower_text))
    
    # Section Score (30 points)
    sections = {'education': False, 'experience': False, 'skills': False}
    section_score = 0
    
    if re.search(r'\beducation\b', lower_text):
        sections['education'] = True
        section_score += 10
    if re.search(r'\bexperience\b|\bemployment history\b|\bwork history\b', lower_text):
        sections['experience'] = True
        section_score += 10
    if re.search(r'\bskills\b|\btechnical skills\b|\bcore competencies\b', lower_text):
        sections['skills'] = True
        section_score += 10
    
    score += section_score
    if section_score < 30:
        missing = [s.capitalize() for s, found in sections.items() if not found]
        insights.append({
            'type': 'error',
            'icon': '❌',
            'text': f"Missing Key Sections: {', '.join(missing)}. Ensure these are clearly titled."
        })
    
    # Contact Info (10 points)
    contact_score = 0
    if re.search(r'[\w\.-]+@[\w\.-]+\.\w+', lower_text):
        contact_score += 5
    if re.search(r'(\(?\d{3}\)?[\s\.-]?)?\d{3}[\s\.-]?\d{4}', lower_text):
        contact_score += 5
    
    score += contact_score
    if contact_score < 10:
        insights.append({
            'type': 'error',
            'icon': '📧',
            'text': 'Contact Info: Email and/or Phone appears to be missing or incomplete.'
        })
    
    # Action Verbs (30 points)
    found_verbs = set()
    for verb in ACTION_VERBS:
        if re.search(rf'\b{verb}\b', lower_text):
            found_verbs.add(verb)
    
    action_verbs_score = min(len(found_verbs) * 2, 30)
    score += action_verbs_score
    
    if action_verbs_score == 0:
        insights.append({
            'type': 'error',
            'icon': '⚡',
            'text': "Action Verbs: Your resume lacks action verbs. Start with 'Managed', 'Developed', 'Led'."
        })
    elif action_verbs_score < 15:
        insights.append({
            'type': 'warning',
            'icon': '💡',
            'text': 'Action Verbs: Good start! Try using more variety in your action verbs.'
        })
    
    # Quantifiable Metrics (20 points)
    quant_score = 0
    if re.search(r'\d+%', lower_text):
        quant_score += 10
    if re.search(r'\$\d+[\d,]*', lower_text):
        quant_score += 5
    if re.search(r'\bincreased by\b|\bdecreased by\b|\breduced by\b|\bgrew by\b', lower_text):
        quant_score += 5
    
    quant_score = min(quant_score, 20)
    score += quant_score
    
    if quant_score == 0:
        insights.append({
            'type': 'warning',
            'icon': '📊',
            'text': "Quantify Impact: Add metrics like 'Increased sales by 20%' or 'Managed team of 5'."
        })
    
    # Length (10 points)
    length_score = 0
    if 300 <= word_count <= 1000:
        length_score = 10
    elif 200 <= word_count < 300 or 1000 < word_count <= 1500:
        length_score = 5
    
    score += length_score
    if length_score < 10:
        insights.append({
            'type': 'warning',
            'icon': '📝',
            'text': f'Length: Your resume is {word_count} words. Aim for 300-1000 words (1-2 pages).'
        })
    
    if not insights and score > 80:
        insights.append({
            'type': 'success',
            'icon': '✅',
            'text': 'Excellent! Your resume follows best practices and is well-structured!'
        })
    
    return score, insights

# --- MAIN APP ---

# Initialize session state for modals
if 'show_help' not in st.session_state:
    st.session_state.show_help = False
if 'show_signup' not in st.session_state:
    st.session_state.show_signup = False
if 'total_analyzed' not in st.session_state:
    st.session_state.total_analyzed = 1247  # Demo counter
if 'avg_score' not in st.session_state:
    st.session_state.avg_score = 78  # Demo average

# Top Navigation - Enhanced Version
nav_col1, nav_col2, nav_col3 = st.columns([2, 2, 1.5])

with nav_col1:
    st.markdown("""
    <div style="display: flex; align-items: center; gap: 1rem; padding: 1rem 0;">
        <div style="width: 50px; height: 50px; background: linear-gradient(135deg, #7c3aed 0%, #a855f7 50%, #ec4899 100%); 
                    border-radius: 14px; display: flex; align-items: center; justify-content: center; font-size: 1.8rem;
                    box-shadow: 0 8px 25px rgba(124, 58, 237, 0.5); position: relative;">
            <div style="position: absolute; inset: -2px; border-radius: 14px; padding: 2px; 
                        background: linear-gradient(45deg, #a78bfa, #ec4899, #7c3aed); 
                        -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
                        -webkit-mask-composite: xor; mask-composite: exclude;"></div>
            📊
        </div>
        <div>
            <div style="font-size: 1.5rem; font-weight: 800; background: linear-gradient(135deg, #ffffff 0%, #e0e7ff 50%, #ddd6fe 100%);
                        -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; 
                        letter-spacing: -1px;">
                AI Resume Analyzer
            </div>
            <div style="font-size: 0.7rem; color: #a78bfa; font-weight: 500; letter-spacing: 2px; 
                        text-transform: uppercase; margin-top: -2px;">
                POWERED BY ADVANCED AI
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with nav_col2:
    st.markdown(f"""
    <div style="display: flex; align-items: center; gap: 1.5rem; padding: 1rem 0; justify-content: center;">
        <div style="display: flex; align-items: center; gap: 0.5rem; padding: 0.5rem 1rem;
                    background: rgba(167, 139, 250, 0.1); border-radius: 10px; 
                    border: 1px solid rgba(167, 139, 250, 0.2);">
            <span style="font-size: 1.2rem;">👥</span>
            <div>
                <div style="font-weight: 700; color: white; font-size: 1.1rem;">{st.session_state.total_analyzed:,}</div>
                <div style="font-size: 0.7rem; color: #a78bfa;">Resumes Analyzed</div>
            </div>
        </div>
        <div style="display: flex; align-items: center; gap: 0.5rem; padding: 0.5rem 1rem;
                    background: rgba(16, 185, 129, 0.1); border-radius: 10px; 
                    border: 1px solid rgba(16, 185, 129, 0.2);">
            <span style="font-size: 1.2rem;">⭐</span>
            <div>
                <div style="font-weight: 700; color: white; font-size: 1.1rem;">{st.session_state.avg_score}/100</div>
                <div style="font-size: 0.7rem; color: #6ee7b7;">Average Score</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with nav_col3:
    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        if st.button("❓ Help", key="help_btn", use_container_width=True):
            st.session_state.show_help = not st.session_state.show_help
    with btn_col2:
        if st.button("✨ Premium", key="signup_btn", use_container_width=True):
            st.session_state.show_signup = not st.session_state.show_signup

st.markdown("<br>", unsafe_allow_html=True)

# Show Help Modal
if st.session_state.show_help:
    st.info("""
    ### 📘 How to Use AI Resume Analyzer
    
    **Step 1:** Choose to either paste your resume text or upload a file (PDF/TXT supported)
    
    **Step 2:** Click "🔍 Analyze Resume" to get your quality score and insights
    
    **Step 3 (Optional):** Add a job description to see how well your resume matches
    
    **What We Analyze:**
    - ✅ Key sections (Education, Experience, Skills)
    - ✅ Contact information completeness
    - ✅ Action verbs usage
    - ✅ Quantifiable achievements
    - ✅ Resume length and formatting
    - ✅ Skills matching with job description
    
    **Tips for Best Results:**
    - Use clear section headings
    - Include metrics and numbers
    - Start bullet points with strong action verbs
    - Keep it concise (1-2 pages)
    """)

# Show Signup Modal
if st.session_state.show_signup:
    st.success("""
    ### ✨ Get Premium Features (Coming Soon!)
    
    **Free Features:**
    - Resume quality scoring
    - Job match analysis
    - Skills extraction
    - Improvement suggestions
    
    **Premium Features (Coming Soon):**
    - 🎯 ATS optimization checker
    - 📊 Industry-specific benchmarking
    - 💼 Multiple resume versions
    - 🤖 AI-powered rewriting suggestions
    - 📈 Cover letter generator
    
    Stay tuned for our launch!
    """)

# Hero Section
st.markdown("""
<div class="hero-section">
    <div class="hero-badge">
        ✨ Powered by AI • Free to Use
    </div>
    <div class="hero-title">
        Your Resume,<br>Supercharged
    </div>
    <div class="hero-subtitle">
        Get instant feedback on your resume quality and job match score
    </div>
</div>
""", unsafe_allow_html=True)

# Feature Pills
st.markdown("""
<div class="feature-pills">
    <div class="feature-pill">
        <span class="feature-icon">⚡</span>
        <span class="feature-label">Instant Analysis</span>
    </div>
    <div class="feature-pill">
        <span class="feature-icon">🎯</span>
        <span class="feature-label">Job Matching</span>
    </div>
    <div class="feature-pill">
        <span class="feature-icon">💡</span>
        <span class="feature-label">Smart Insights</span>
    </div>
    <div class="feature-pill">
        <span class="feature-icon">🔒</span>
        <span class="feature-label">100% Private</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# Main Content Area
tab1, tab2 = st.tabs(["📝 Resume Analysis", "🎯 Job Match"])

# --- TAB 1: RESUME ANALYSIS ---
with tab1:
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown("""
        <div class="glass-card">
            <div class="card-header">
                <div class="card-icon">📄</div>
                <div>
                    <div class="card-title">Your Resume</div>
                    <div class="card-subtitle">Paste text or upload a file</div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        input_method = st.radio(
            "Input Method:",
            ["📝 Paste Text", "📁 Upload File"],
            horizontal=True,
            label_visibility="collapsed"
        )
        
        resume_text = ""
        
        if input_method == "📝 Paste Text":
            resume_text = st.text_area(
                "Paste your resume here:",
                height=400,
                placeholder="Paste your resume content here...\n\nInclude all sections: contact info, education, experience, skills, etc.",
                label_visibility="collapsed"
            )
        else:
            uploaded_file = st.file_uploader(
                "Upload Resume",
                type=['txt', 'pdf'],
                label_visibility="collapsed"
            )
            
            if uploaded_file:
                resume_text = extract_text_from_file(uploaded_file)
                if resume_text:
                    st.success(f"✅ File loaded: {uploaded_file.name}")
                    with st.expander("📄 View Extracted Text"):
                        st.text(resume_text[:500] + "..." if len(resume_text) > 500 else resume_text)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Analyze Button
        st.markdown("<br>", unsafe_allow_html=True)
        analyze_btn = st.button("🔍 Analyze Resume", use_container_width=True, type="primary")
    
    with col2:
        if analyze_btn and resume_text:
            with st.spinner("🔄 Analyzing your resume..."):
                time.sleep(1.5)  # Simulate processing
                
                score, insights = analyze_resume_quality(resume_text)
                skills = extract_skills(resume_text)
                
                # Score Display
                st.markdown(f"""
                <div class="score-container">
                    <div class="score-value">{score}/100</div>
                    <div class="score-label">Resume Quality Score</div>
                    <div class="star-rating">
                        {'⭐' * (score // 20)}{'☆' * (5 - score // 20)}
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Status Badge
                if score >= 80:
                    status_class = "status-excellent"
                    status_text = "🎉 Excellent Resume!"
                elif score >= 60:
                    status_class = "status-good"
                    status_text = "👍 Good Resume"
                else:
                    status_class = "status-needs-work"
                    status_text = "⚠️ Needs Improvement"
                
                st.markdown(f"""
                <div class="status-badge {status_class}">
                    {status_text}
                </div>
                """, unsafe_allow_html=True)
                
                # Progress Bar
                st.progress(score / 100)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Insights
                st.markdown("""
                <div class="glass-card">
                    <div class="card-header">
                        <div class="card-icon">💡</div>
                        <div>
                            <div class="card-title">Key Insights</div>
                            <div class="card-subtitle">Recommendations to improve your resume</div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                if insights:
                    for insight in insights:
                        st.markdown(f"""
                        <div class="insight-card insight-{insight['type']}">
                            <div class="insight-icon">{insight['icon']}</div>
                            <div class="insight-text">{insight['text']}</div>
                        </div>
                        """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="insight-card insight-success">
                        <div class="insight-icon">✅</div>
                        <div class="insight-text">Great job! Your resume looks solid.</div>
                    </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("</div>", unsafe_allow_html=True)
                
                # Skills Found
                if skills:
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.markdown("""
                    <div class="glass-card">
                        <div class="card-header">
                            <div class="card-icon">🛠️</div>
                            <div>
                                <div class="card-title">Skills Detected</div>
                                <div class="card-subtitle">Technical skills found in your resume</div>
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    skills_html = "".join([f'<span class="skill-pill">{skill}</span>' for skill in sorted(skills)])
                    st.markdown(f'<div>{skills_html}</div>', unsafe_allow_html=True)
                    st.markdown("</div>", unsafe_allow_html=True)
        
        elif analyze_btn and not resume_text:
            st.warning("⚠️ Please paste your resume text or upload a file first!")
        else:
            st.markdown("""
            <div class="glass-card" style="text-align: center; padding: 4rem 2rem;">
                <div style="font-size: 4rem; margin-bottom: 1rem;">📊</div>
                <div style="font-size: 1.3rem; color: #c4b5fd; font-weight: 600;">
                    Your analysis results will appear here
                </div>
                <div style="font-size: 1rem; color: #a78bfa; margin-top: 1rem;">
                    Enter your resume and click "Analyze Resume" to get started
                </div>
            </div>
            """, unsafe_allow_html=True)

# --- TAB 2: JOB MATCH ---
with tab2:
    col1, col2 = st.columns([1, 1], gap="large")
    
    with col1:
        st.markdown("""
        <div class="glass-card">
            <div class="card-header">
                <div class="card-icon">📄</div>
                <div>
                    <div class="card-title">Your Resume</div>
                    <div class="card-subtitle">Paste or upload your resume</div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        input_method_match = st.radio(
            "Input Method:",
            ["📝 Paste Text", "📁 Upload File"],
            horizontal=True,
            label_visibility="collapsed",
            key="input_method_match"
        )
        
        resume_match = ""
        
        if input_method_match == "📝 Paste Text":
            resume_match = st.text_area(
                "Resume:",
                height=250,
                placeholder="Paste your resume here...",
                key="resume_match",
                label_visibility="collapsed"
            )
        else:
            uploaded_file_match = st.file_uploader(
                "Upload Resume for Job Match",
                type=['txt', 'pdf'],
                label_visibility="collapsed",
                key="upload_match"
            )
            
            if uploaded_file_match:
                resume_match = extract_text_from_file(uploaded_file_match)
                if resume_match:
                    st.success(f"✅ File loaded: {uploaded_file_match.name}")
                    with st.expander("📄 View Extracted Text"):
                        st.text(resume_match[:500] + "..." if len(resume_match) > 500 else resume_match)
        
        st.markdown("</div><br>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class="glass-card">
            <div class="card-header">
                <div class="card-icon">💼</div>
                <div>
                    <div class="card-title">Job Description</div>
                    <div class="card-subtitle">Paste the job posting you're applying for</div>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        job_description = st.text_area(
            "Job Description:",
            height=250,
            placeholder="Paste the job description here...\n\nInclude requirements, responsibilities, and preferred qualifications.",
            key="job_desc",
            label_visibility="collapsed"
        )
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        match_btn = st.button("🎯 Calculate Match", use_container_width=True, type="primary")
    
    with col2:
        if match_btn and resume_match and job_description:
            with st.spinner("🔄 Calculating job match..."):
                time.sleep(1.5)
                
                resume_skills = extract_skills(resume_match)
                job_skills = extract_skills(job_description)
                
                if job_skills:
                    matched_skills = resume_skills.intersection(job_skills)
                    missing_skills = job_skills - resume_skills
                    match_percentage = int((len(matched_skills) / len(job_skills)) * 100)
                else:
                    matched_skills = set()
                    missing_skills = set()
                    match_percentage = 0
                
                # Match Hero
                st.markdown(f"""
                <div class="match-hero">
                    <div class="match-percentage">{match_percentage}%</div>
                    <div class="match-title">Match Score</div>
                    <div class="match-subtitle">Your resume matches this job description</div>
                </div>
                """, unsafe_allow_html=True)
                
                # Metrics
                col_a, col_b, col_c = st.columns(3)
                with col_a:
                    st.metric("Total Skills Required", len(job_skills))
                with col_b:
                    st.metric("Skills Matched", len(matched_skills))
                with col_c:
                    st.metric("Skills Missing", len(missing_skills))
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Matched Skills
                if matched_skills:
                    st.markdown("""
                    <div class="glass-card">
                        <div class="card-header">
                            <div class="card-icon">✅</div>
                            <div>
                                <div class="card-title">Matched Skills</div>
                                <div class="card-subtitle">Skills you have that match the job</div>
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    matched_html = "".join([f'<span class="skill-pill skill-matched">✓ {skill}</span>' for skill in sorted(matched_skills)])
                    st.markdown(f'<div>{matched_html}</div>', unsafe_allow_html=True)
                    st.markdown("</div>", unsafe_allow_html=True)
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # Missing Skills
                if missing_skills:
                    st.markdown("""
                    <div class="glass-card">
                        <div class="card-header">
                            <div class="card-icon">⚠️</div>
                            <div>
                                <div class="card-title">Missing Skills</div>
                                <div class="card-subtitle">Consider adding these to your resume</div>
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    missing_html = "".join([f'<span class="skill-pill skill-missing">✗ {skill}</span>' for skill in sorted(missing_skills)])
                    st.markdown(f'<div>{missing_html}</div>', unsafe_allow_html=True)
                    st.markdown("</div>", unsafe_allow_html=True)
                
                # Recommendations
                st.markdown("<br>", unsafe_allow_html=True)
                if match_percentage >= 80:
                    st.success("🎉 Excellent match! Your resume aligns well with this job. Apply with confidence!")
                elif match_percentage >= 60:
                    st.info("👍 Good match! Consider highlighting or adding the missing skills if you have experience with them.")
                else:
                    st.warning("⚠️ Consider tailoring your resume to include more of the required skills for a better match.")
        
        elif match_btn and (not resume_match or not job_description):
            st.warning("⚠️ Please provide both your resume and the job description!")
        else:
            st.markdown("""
            <div class="glass-card" style="text-align: center; padding: 4rem 2rem;">
                <div style="font-size: 4rem; margin-bottom: 1rem;">🎯</div>
                <div style="font-size: 1.3rem; color: #c4b5fd; font-weight: 600;">
                    Job match results will appear here
                </div>
                <div style="font-size: 1rem; color: #a78bfa; margin-top: 1rem;">
                    Enter both resume and job description to calculate match
                </div>
            </div>
            """, unsafe_allow_html=True)

# Footer
st.markdown("<br><br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; padding: 2rem; color: #a78bfa; font-size: 0.9rem;">
    <p>Made with ❤️ by AI Resume Analyzer</p>
    <p style="font-size: 0.8rem; color: #7c3aed;">Your resume data is processed locally and never stored</p>
</div>
""", unsafe_allow_html=True)