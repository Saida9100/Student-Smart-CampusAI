import streamlit as st
import pandas as pd
from utils.database import read_db, write_db
from utils.helper import generate_id, log_activity

def render_notices_page():
    st.title("📄 Notice Board")
    
    tab1, tab2 = st.tabs(["Notice Board", "Manage Notices"])
    
    with tab1:
        notices = read_db("notices.json")
        if not notices:
            st.info("No notices available.")
        else:
            # Display as a grid of cards
            cols = st.columns(3)
            for idx, notice in enumerate(notices):
                col = cols[idx % 3]
                with col:
                    st.markdown(f"""
                    <div class="custom-card">
                        <div style="background-color: #f8f9fa; padding: 5px 10px; border-radius: 5px; font-size: 0.8em; color: #4318ff; display: inline-block; margin-bottom: 10px;">
                            {notice['category']}
                        </div>
                        <h4 style="margin-top:0;">{notice['title']}</h4>
                        <p style="font-size: 0.9em; color: #555;">{notice['description']}</p>
                        <hr style="margin: 10px 0;">
                        <small style="color: #888;">Expires: {notice['expiry_date']}</small>
                    </div>
                    """, unsafe_allow_html=True)
                    
    with tab2:
        st.subheader("Add Notice")
        with st.form("notice_form"):
            title = st.text_input("Notice Title")
            desc = st.text_area("Notice Description")
            category = st.selectbox("Category", ["General", "Academic", "Exam", "Event", "Urgent"])
            expiry = st.date_input("Expiry Date")
            
            if st.form_submit_button("Post Notice"):
                if not title or not desc:
                    st.error("Title and description required.")
                else:
                    try:
                        notices_list = read_db("notices.json")
                        n_id = generate_id("NOT", "notices.json", "id")
                        new_notice = {
                            "id": n_id,
                            "title": title,
                            "description": desc,
                            "category": category,
                            "expiry_date": expiry.strftime("%Y-%m-%d")
                        }
                        notices_list.append(new_notice)
                        write_db("notices.json", notices_list)
                        log_activity(f"Posted notice: {title}", st.session_state.get('username'))
                        st.success("Notice posted successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error posting notice: {str(e)}")
                        
        st.subheader("Manage Notices")
        notices = read_db("notices.json")
        if notices:
            df = pd.DataFrame(notices)
            st.dataframe(df, use_container_width=True)
            
            del_id = st.text_input("Enter Notice ID to delete (e.g. NOT001)")
            if st.button("Delete Notice"):
                try:
                    updated = [n for n in notices if n.get("id") != del_id]
                    if len(updated) < len(notices):
                        write_db("notices.json", updated)
                        log_activity(f"Deleted notice: {del_id}", st.session_state.get('username'))
                        st.success("Deleted successfully.")
                        st.rerun()
                    else:
                        st.warning("ID not found.")
                except Exception as e:
                    st.error(f"Deletion failed: {str(e)}")
