import streamlit as st
from utils.database import read_db, write_db
from utils.auth import hash_password
from utils.helper import log_activity

def render_settings_page():
    st.title("⚙️ Settings")
    
    st.subheader("Profile Settings")
    
    users = read_db("users.json")
    current_user = None
    for u in users:
        if u.get('username') == st.session_state.get('username'):
            current_user = u
            break
            
    if current_user:
        with st.form("profile_form"):
            new_fullname = st.text_input("Full Name", value=current_user.get('fullname', ''))
            new_phone = st.text_input("Mobile Number", value=current_user.get('phone', ''))
            
            if st.form_submit_button("Update Profile"):
                try:
                    for u in users:
                        if u.get('username') == current_user['username']:
                            u['fullname'] = new_fullname
                            u['phone'] = new_phone
                    write_db("users.json", users)
                    st.session_state['fullname'] = new_fullname
                    log_activity("Updated profile", current_user['username'])
                    st.success("Profile updated successfully!")
                except Exception as e:
                    st.error(f"Failed to update profile: {str(e)}")
                    
        st.subheader("Change Password")
        with st.form("password_form"):
            new_pass = st.text_input("New Password", type="password")
            conf_pass = st.text_input("Confirm New Password", type="password")
            
            if st.form_submit_button("Change Password"):
                if len(new_pass) < 8:
                    st.error("Password must be at least 8 characters.")
                elif new_pass != conf_pass:
                    st.error("Passwords do not match.")
                else:
                    try:
                        for u in users:
                            if u.get('username') == current_user['username']:
                                u['password'] = hash_password(new_pass)
                        write_db("users.json", users)
                        log_activity("Changed password", current_user['username'])
                        st.success("Password changed successfully!")
                    except Exception as e:
                        st.error(f"Failed to change password: {str(e)}")
    else:
        st.error("User data not found.")
