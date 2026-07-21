import streamlit as st
from utils.auth import hash_password, is_username_taken, is_email_taken
from utils.validation import validate_registration_fields
from utils.database import read_db, write_db
from utils.helper import log_activity

def render_register_page():
    st.markdown("<h1 style='text-align: center;'>Create an Account</h1>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="custom-card">', unsafe_allow_html=True)
        with st.form("register_form"):
            fullname = st.text_input("Full Name")
            username = st.text_input("Username")
            email = st.text_input("Email")
            phone = st.text_input("Mobile Number")
            
            dept = st.selectbox("Department", ["Computer Science", "Electrical", "Mechanical", "Civil", "Business"])
            year = st.selectbox("Year", ["1st Year", "2nd Year", "3rd Year", "4th Year"])
            
            password = st.text_input("Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")
            
            submit_btn = st.form_submit_button("Register", use_container_width=True)
            
            if submit_btn:
                is_valid, msg = validate_registration_fields(
                    fullname, username, email, phone, dept, year, password, confirm_password
                )
                
                if not is_valid:
                    st.error(msg)
                elif is_username_taken(username):
                    st.error("Username already taken. Please choose another one.")
                elif is_email_taken(email):
                    st.error("Email already registered.")
                else:
                    try:
                        # Save user to DB
                        users = read_db("users.json")
                        hashed_pw = hash_password(password)
                        new_user = {
                            "fullname": fullname,
                            "username": username,
                            "email": email,
                            "phone": phone,
                            "department": dept,
                            "year": year,
                            "password": hashed_pw
                        }
                        users.append(new_user)
                        write_db("users.json", users)
                        
                        log_activity("User Registered", username)
                        st.success("Registration successful! You can now login.")
                    except Exception as e:
                        st.error(f"Registration failed: {str(e)}")
                        
        st.markdown('</div>', unsafe_allow_html=True)
