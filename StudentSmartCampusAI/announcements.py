import streamlit as st
import pandas as pd
from utils.database import read_db, write_db
from utils.helper import generate_id, log_activity, get_current_date

def render_announcements_page():
    st.title("📢 Announcements")
    
    tab1, tab2 = st.tabs(["View Announcements", "Manage Announcements"])
    
    with tab1:
        announcements = read_db("announcements.json")
        if not announcements:
            st.info("No announcements available.")
        else:
            search = st.text_input("Search Announcements")
            
            # Sort by date descending
            announcements.sort(key=lambda x: x.get('date', ''), reverse=True)
            
            for ann in announcements:
                if search.lower() in ann['title'].lower() or search.lower() in ann['description'].lower():
                    # Color coding by priority
                    prio_color = "#28a745" if ann['priority'] == "Low" else "#ffc107" if ann['priority'] == "Medium" else "#dc3545"
                    
                    st.markdown(f"""
                    <div class="custom-card" style="border-left: 5px solid {prio_color};">
                        <h3 style="margin-top:0;">{ann['title']}</h3>
                        <p style="color: #666; font-size: 0.9em;">📅 {ann['date']} | 👤 {ann['author']} | 🔴 Priority: {ann['priority']}</p>
                        <p>{ann['description']}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
    with tab2:
        st.subheader("Create Announcement")
        with st.form("announcement_form"):
            title = st.text_input("Title")
            desc = st.text_area("Description")
            priority = st.selectbox("Priority", ["High", "Medium", "Low"])
            
            if st.form_submit_button("Publish Announcement"):
                if not title or not desc:
                    st.error("Title and Description are required.")
                else:
                    try:
                        anns = read_db("announcements.json")
                        ann_id = generate_id("ANN", "announcements.json", "id")
                        new_ann = {
                            "id": ann_id,
                            "title": title,
                            "description": desc,
                            "date": get_current_date(),
                            "priority": priority,
                            "author": st.session_state.get('fullname', 'Admin')
                        }
                        anns.append(new_ann)
                        write_db("announcements.json", anns)
                        log_activity(f"Created announcement: {title}", st.session_state.get('username'))
                        st.success("Announcement published successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error publishing: {str(e)}")
                        
        st.subheader("Delete Announcement")
        del_id = st.text_input("Enter Announcement ID to delete (e.g. ANN001)")
        if st.button("Delete"):
            try:
                anns = read_db("announcements.json")
                updated_anns = [a for a in anns if a.get("id") != del_id]
                if len(updated_anns) < len(anns):
                    write_db("announcements.json", updated_anns)
                    log_activity(f"Deleted announcement: {del_id}", st.session_state.get('username'))
                    st.success("Deleted successfully.")
                else:
                    st.warning("Announcement ID not found.")
            except Exception as e:
                st.error(f"Error deleting: {str(e)}")
