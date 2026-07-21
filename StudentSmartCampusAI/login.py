import streamlit as st
from utils.auth import login_user
from utils.helper import log_activity

def render_login_page():
    st.markdown("<h1 style='text-align: center;'>Welcome to Smart Campus AI</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #a3aed0;'>Login to access your dashboard</p>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        with st.form("login_form"):
            username = st.text_input("Username or Email")
            password = st.text_input("Password", type="password")
            remember_me = st.checkbox("Remember Me")
            
            submit_btn = st.form_submit_button("Login", use_container_width=True)
            
            if submit_btn:
                if not username or not password:
                    st.warning("Please enter both username and password.")
                else:
                    success, message = login_user(username, password)
                    if success:
                        st.success(message)
                        log_activity("Login", username)
                        st.rerun()
                    else:
                        st.error(message)
        
        if st.button("Forgot Password?", type="tertiary"):
            st.info("Password reset link sent to registered email! (Simulated)")
            
        st.markdown('</div>', unsafe_allow_html=True)
