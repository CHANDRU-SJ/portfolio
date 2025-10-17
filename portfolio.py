import streamlit as st
from streamlit_lottie import st_lottie
import requests
import smtplib
from email.mime.text import MIMEText

# --- SETTINGS ---
st.set_page_config(page_title="Chandru S | Portfolio", page_icon="💻", layout="wide")

# --- UTILITY FUNCTIONS ---
def load_lottieurl(url: str):
    try:
        r = requests.get(url)
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None

def send_email_notification(name, email, message):
    try:
        sender_email = "your_email@example.com"  # replace with your email
        receiver_email = "your_email@example.com"  # same or any recipient
        password = st.secrets["EMAIL_PASSWORD"]  # securely stored in Streamlit Cloud

        msg = MIMEText(f"Name: {name}\nEmail: {email}\nMessage: {message}")
        msg["Subject"] = f"Portfolio Contact: {name}"
        msg["From"] = sender_email
        msg["To"] = receiver_email

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, msg.as_string())
        return True
    except Exception as e:
        st.error(f"Email sending failed: {e}")
        return False

# --- ASSETS ---
lottie_coding = load_lottieurl("https://assets10.lottiefiles.com/packages/lf20_9cyyl8i4.json")

# --- CUSTOM CSS ---
st.markdown(
    """
    <style>
        /* Fixed Light Gradient Background */
        [data-testid="stAppViewContainer"] {
            background: linear-gradient(135deg, #f8f9fa, #e0eafc, #cfdef3);
            color: #212529;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #e0eafc, #cfdef3);
        }

        h1, h2, h3, h4, h5, h6 { color: #212529 !important; }

        .big-font {
            font-size: 2.7rem !important;
            font-weight: 700;
            color: #212529;
        }

        .subtitle {
            color: #555;
            font-size: 1.2rem;
        }

        .stButton>button, .stLinkButton>button {
            background: linear-gradient(90deg, #36d1dc, #5b86e5);
            color: white !important;
            border: none;
            border-radius: 10px;
            padding: 0.6rem 1.2rem;
            font-weight: 600;
            transition: 0.3s ease-in-out;
            cursor: pointer;
        }

        .stButton>button:hover, .stLinkButton>button:hover {
            transform: scale(1.05);
            background: linear-gradient(90deg, #43cea2, #185a9d);
        }

        footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

# --- HEADER SECTION ---
with st.container():
    st.markdown("<h1 class='big-font'>Hi, I'm Chandru 👋</h1>", unsafe_allow_html=True)
    st.markdown(
        "<p class='subtitle'>Software Engineer | Backend Developer | Python • Django • Angular • MongoDB</p>",
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns([2, 1])
    with col1:
        st.write(
            """
            Passionate software engineer with over 3 years of experience designing and developing scalable backend systems, APIs, and automation platforms.
            Proficient in Python, Django, FastAPI, Angular, and MongoDB — with a strong focus on performance, scalability, and code quality.
            """
        )
        with open("chandrus_SDE.pdf", "rb") as f:
            st.download_button(
                label="📄 Download Resume",
                data=f,
                file_name="chandrus_SDE.pdf",
                help="Download my latest resume"
            )

    with col2:
        if lottie_coding:
            st_lottie(lottie_coding, height=250, key="coding")

# --- SKILLS ---
st.markdown("---")
st.subheader("💡 Technical Skills")
st.write(
    """
    **Languages:** Python, TypeScript, JavaScript, SQL, HTML, CSS  
    **Frameworks:** Django REST, FastAPI, Angular, Flask  
    **Databases:** PostgreSQL, MongoDB, MySQL  
    **DevOps:** Docker, GitHub Actions, AWS EC2, Streamlit Cloud  
    **Tools:** Pytest, Postman, JIRA, Selenium
    """
)

# --- EXPERIENCE ---
st.markdown("---")
st.subheader("💼 Professional Experience")

st.write(
    """
    **Software Development Engineer — Emami Limited**  
    *Aug 2022 – Present*  
    - Built and optimized microservices handling millions of API requests monthly.
    - Automated product data scraping pipelines using Selenium and BeautifulSoup.
    - Designed data-driven dashboards and workflow automation tools.
    """
)

st.write(
    """
    **Python Developer — Freelance Projects**  
    *2020 – 2022*  
    - Developed full-stack apps for clients in retail and analytics.
    - Integrated payment gateways and implemented authentication systems.
    - Created ETL data pipelines and optimized database schemas.
    """
)

# --- PROJECTS ---
st.markdown("---")
st.subheader("🚀 Featured Projects")

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("**Sales Optimization Platform**")
    st.write(
        "Built an analytics platform using Django REST + Angular to visualize sales metrics and optimize performance with ML-backed recommendations."
    )
    st.link_button("🔗 View", "https://github.com/chandru-salesopt")

with col2:
    st.markdown("**Automated Scraping System**")
    st.write(
        "Automated data collection from e-commerce sites using Python, Selenium, and parallel execution — reducing runtime by 80%."
    )
    st.link_button("🔗 View", "https://github.com/chandru-scraper")

with col3:
    st.markdown("**AI Resume Chatbot**")
    st.write(
        "Implemented a Streamlit + LangChain chatbot that answers questions based on uploaded resumes using LLM inference APIs."
    )
    st.link_button("🔗 View", "https://github.com/chandru-resume-bot")

# --- EDUCATION ---
st.markdown("---")
st.subheader("🎓 Education")
st.write("**B.E. Computer Science and Engineering**, Anna University (2018 – 2022)")

# --- CONTACT SECTION ---
st.markdown("---")
st.subheader("📬 Get In Touch")
col1, col2 = st.columns(2)

with col1:
    st.write("📧 chandrusakthi063@gmail.com")
    st.write("📞 +91 6374726783")
    st.write("🌐 [LinkedIn](https://linkedin.com/in/chandrusakthivel)")
    st.write("💻 [GitHub](https://github.com/chandrusakthivel)")

with col2:
    with st.form("contact_form"):
        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        message = st.text_area("Message")
        submitted = st.form_submit_button("Send Message")
        if submitted:
            if send_email_notification(name, email, message):
                st.success(f"Thank you, {name}! Your message has been sent successfully.")

# --- FOOTER ---
st.markdown(
    """
    <div style='text-align: center; margin-top: 2rem; font-size: 0.9rem; color: #666;'>
    © 2025 Chandru S — Built with ❤️ using Streamlit
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Additional files: requirements.txt, README.md, .github workflow sample
# (Include these sections below for developer convenience.)
# -----------------------------------------------------------------------------

# requirements.txt
# streamlit==1.26.0
# streamlit-extras==0.6.0
# pillow==9.0.0

# .github/workflows/ci.yml (GitHub Actions - run basic lint & tests)
# name: CI
# on: [push, pull_request]
# jobs:
#   build:
#     runs-on: ubuntu-latest
#     steps:
#       - uses: actions/checkout@v4
#       - name: Set up Python
#         uses: actions/setup-python@v4
#         with:
#           python-version: '3.10'
#       - name: Install dependencies
#         run: |
#           python -m pip install --upgrade pip
#           pip install -r requirements.txt
#       - name: Lint with flake8
#         run: |
#           pip install flake8
#           flake8 --max-line-length=88

# README.md (deployment summary)
# - Create a GitHub repo and push these files (app.py, requirements.txt, README.md)
# - Connect the repo to Streamlit Cloud (app: app.py)
# - Configure secrets (if wiring contact form or analytics)
# - Deploy and use Cloud's auto-deploy from main branch
