import streamlit as st
import os

# Page configuration
st.set_page_config(
    page_title="Student Smart Campus AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load CSS
def load_css():
    css_path = os.path.join("assets", "style.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Initialize session state for routing and authentication
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "current_page" not in st.session_state:
    st.session_state["current_page"] = "Login"

# Import pages (lazy loading)
import login
import register
import dashboard
import students
import attendance
import announcements
import notices
import history
import settings
import ai_assistant
from utils.auth import logout_user
from utils.helper import log_activity

def navigation():
    if not st.session_state["logged_in"]:
        # Unauthenticated Routing
        page = st.sidebar.radio("Navigation", ["Login", "Register"])
        if page == "Login":
            login.render_login_page()
        elif page == "Register":
            register.render_register_page()
    else:
        # Authenticated Routing
        st.sidebar.title(f"Welcome, {st.session_state.get('fullname', 'User')}")
        
        pages = {
            "🏠 Dashboard": dashboard.render_dashboard,
            "👨‍🎓 Students": students.render_students_page,
            "✅ Attendance": attendance.render_attendance_page,
            "📢 Announcements": announcements.render_announcements_page,
            "📄 Notices": notices.render_notices_page,
            "🤖 AI Assistant": ai_assistant.render_ai_page,
            "📜 History": history.render_history_page,
            "⚙️ Settings": settings.render_settings_page,
        }
        
        selection = st.sidebar.radio("Go to", list(pages.keys()))
        
        # Logout button in sidebar
        if st.sidebar.button("🚪 Logout"):
            log_activity("Logout", st.session_state.get('username'))
            logout_user()
            st.rerun()
            
        # Render the selected page
        page_func = pages[selection]
        page_func()

if __name__ == "__main__":
    navigation()
