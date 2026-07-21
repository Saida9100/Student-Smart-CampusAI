import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from utils.database import read_db, write_db
from utils.helper import log_activity, get_current_date

def render_attendance_page():
    st.title("✅ Attendance Module")
    
    tab1, tab2, tab3 = st.tabs(["Mark Attendance", "Attendance History", "Statistics"])
    
    students = read_db("students.json")
    
    with tab1:
        st.subheader("Mark Daily Attendance")
        if not students:
            st.warning("Please add students first.")
        else:
            col1, col2 = st.columns(2)
            with col1:
                selected_dept = st.selectbox("Select Department", list(set(s['department'] for s in students)))
            with col2:
                selected_date = st.date_input("Date", datetime.now())
                
            dept_students = [s for s in students if s['department'] == selected_dept]
            
            if not dept_students:
                st.info("No students in this department.")
            else:
                with st.form("attendance_form"):
                    attendance_records = []
                    for student in dept_students:
                        st.markdown(f"**{student['name']} ({student['roll_no']})**")
                        status = st.radio(
                            "Status",
                            ["Present", "Absent", "Leave", "Late"],
                            key=f"status_{student['student_id']}",
                            horizontal=True
                        )
                        attendance_records.append({
                            "student_id": student['student_id'],
                            "name": student['name'],
                            "roll_no": student['roll_no'],
                            "department": student['department'],
                            "date": selected_date.strftime("%Y-%m-%d"),
                            "status": status
                        })
                        st.markdown("---")
                        
                    if st.form_submit_button("Submit Attendance", use_container_width=True):
                        try:
                            # Load existing and filter out the same date/dept if overriding
                            db_attendance = read_db("attendance.json")
                            # Remove old records for this dept on this date to allow overwrite
                            date_str = selected_date.strftime("%Y-%m-%d")
                            db_attendance = [a for a in db_attendance if not (a['date'] == date_str and a['department'] == selected_dept)]
                            
                            # Add new
                            db_attendance.extend(attendance_records)
                            write_db("attendance.json", db_attendance)
                            
                            log_activity(f"Marked attendance for {selected_dept} on {date_str}", st.session_state.get('username'))
                            st.success("Attendance saved successfully!")
                        except Exception as e:
                            st.error(f"Failed to save attendance: {str(e)}")

    with tab2:
        st.subheader("Attendance History")
        all_att = read_db("attendance.json")
        if not all_att:
            st.info("No attendance records found.")
        else:
            df = pd.DataFrame(all_att)
            
            fcol1, fcol2 = st.columns(2)
            with fcol1:
                f_date = st.date_input("Filter by Date", value=None)
            with fcol2:
                f_dept = st.selectbox("Filter by Dept", ["All"] + list(df['department'].unique()))
                
            if f_date:
                df = df[df['date'] == f_date.strftime("%Y-%m-%d")]
            if f_dept != "All":
                df = df[df['department'] == f_dept]
                
            st.dataframe(df, use_container_width=True)

    with tab3:
        st.subheader("Generate Statistics")
        all_att = read_db("attendance.json")
        if not all_att:
            st.info("No data available.")
        else:
            df = pd.DataFrame(all_att)
            
            stat_dept = st.selectbox("Department for Stats", ["All"] + list(df['department'].unique()))
            if stat_dept != "All":
                df = df[df['department'] == stat_dept]
                
            if not df.empty:
                status_counts = df['status'].value_counts().reset_index()
                status_counts.columns = ['Status', 'Count']
                
                fig = px.pie(status_counts, values='Count', names='Status', title="Overall Attendance Distribution", hole=0.3)
                st.plotly_chart(fig, use_container_width=True)
                
                # Percentage
                present_count = len(df[df['status'] == 'Present'])
                total_count = len(df)
                st.metric("Overall Attendance Percentage", f"{(present_count/total_count)*100:.1f}%")
            else:
                st.warning("No records for selected filters.")
