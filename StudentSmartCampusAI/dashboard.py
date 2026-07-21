import streamlit as st
import pandas as pd
import plotly.express as px
from utils.database import read_db
from utils.helper import get_current_date

def render_dashboard():
    st.title("📊 Dashboard")
    
    # Load data safely
    students = read_db("students.json")
    attendance = read_db("attendance.json")
    notices = read_db("notices.json")
    announcements = read_db("announcements.json")
    
    total_students = len(students)
    total_notices = len(notices)
    total_announcements = len(announcements)
    
    # Calculate today's attendance
    today = get_current_date()
    todays_attendance = [a for a in attendance if a.get("date") == today]
    present_today = sum(1 for a in todays_attendance if a.get("status") == "Present")
    absent_today = sum(1 for a in todays_attendance if a.get("status") == "Absent")
    
    att_percentage = 0
    if len(todays_attendance) > 0:
        att_percentage = (present_today / len(todays_attendance)) * 100
        
    # KPI Cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="custom-card">
            <div class="card-title">Total Students</div>
            <div class="card-value">👨‍🎓 {total_students}</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        <div class="custom-card">
            <div class="card-title">Total Notices</div>
            <div class="card-value">📄 {total_notices}</div>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown(f"""
        <div class="custom-card">
            <div class="card-title">Present Today</div>
            <div class="card-value" style="color: #05cd99;">✅ {present_today}</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        <div class="custom-card">
            <div class="card-title">Total Announcements</div>
            <div class="card-value">📢 {total_announcements}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="custom-card">
            <div class="card-title">Absent Today</div>
            <div class="card-value" style="color: #e65f5c;">❌ {absent_today}</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        <div class="custom-card">
            <div class="card-title">Attendance Rate</div>
            <div class="card-value">{att_percentage:.1f}%</div>
        </div>
        """, unsafe_allow_html=True)

    # Charts Section
    st.markdown("---")
    c1, c2 = st.columns(2)
    
    with c1:
        st.markdown('<h3>Attendance Overview (Today)</h3>', unsafe_allow_html=True)
        if len(todays_attendance) > 0:
            labels = ["Present", "Absent", "Leave", "Late"]
            values = [
                present_today,
                absent_today,
                sum(1 for a in todays_attendance if a.get("status") == "Leave"),
                sum(1 for a in todays_attendance if a.get("status") == "Late")
            ]
            fig_pie = px.pie(values=values, names=labels, hole=0.4, color_discrete_sequence=px.colors.sequential.Purp)
            st.plotly_chart(fig_pie, use_container_width=True)
        else:
            st.info("No attendance recorded for today yet.")
            
    with c2:
        st.markdown('<h3>Department Wise Students</h3>', unsafe_allow_html=True)
        if students:
            df_students = pd.DataFrame(students)
            dept_counts = df_students['department'].value_counts().reset_index()
            dept_counts.columns = ['Department', 'Count']
            fig_bar = px.bar(dept_counts, x='Department', y='Count', color='Department', color_discrete_sequence=px.colors.qualitative.Pastel)
            st.plotly_chart(fig_bar, use_container_width=True)
        else:
            st.info("No students found.")
            
    # Quick Actions
    st.markdown("### Quick Actions")
    qa1, qa2, qa3, qa4 = st.columns(4)
    with qa1:
        if st.button("➕ Add Student", use_container_width=True):
            st.info("Navigate to Students page to add.")
    with qa2:
        if st.button("✅ Mark Attendance", use_container_width=True):
            st.info("Navigate to Attendance page to mark.")
    with qa3:
        if st.button("📢 New Announcement", use_container_width=True):
            st.info("Navigate to Announcements to create.")
    with qa4:
        if st.button("🌙 Toggle Theme", use_container_width=True):
            st.toast("Use Streamlit's settings menu (top right) to toggle Dark Mode!")
