import streamlit as st
import pandas as pd
from utils.database import read_db, write_db
from utils.helper import generate_id, log_activity

def render_students_page():
    st.title("👨‍🎓 Student Management")
    
    tab1, tab2, tab3 = st.tabs(["View Students", "Add Student", "Search & Filter"])
    
    with tab1:
        students = read_db("students.json")
        if not students:
            st.info("No students registered yet.")
        else:
            df = pd.DataFrame(students)
            st.dataframe(df, use_container_width=True)
            
            # Export functionality
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Export to CSV",
                data=csv,
                file_name='students.csv',
                mime='text/csv',
            )

    with tab2:
        st.subheader("Add New Student")
        with st.form("add_student_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                name = st.text_input("Full Name")
                roll_no = st.text_input("Roll Number")
                email = st.text_input("Email")
                phone = st.text_input("Phone Number")
                
            with col2:
                dept = st.selectbox("Department", ["Computer Science", "Electrical", "Mechanical", "Civil", "Business"])
                year = st.selectbox("Year", ["1st Year", "2nd Year", "3rd Year", "4th Year"])
                sem = st.selectbox("Semester", ["1", "2", "3", "4", "5", "6", "7", "8"])
                address = st.text_area("Address")
                
            submit = st.form_submit_button("Add Student", use_container_width=True)
            
            if submit:
                if not name or not roll_no:
                    st.error("Name and Roll Number are required.")
                else:
                    try:
                        students_list = read_db("students.json")
                        student_id = generate_id("STU", "students.json", "student_id")
                        
                        new_student = {
                            "student_id": student_id,
                            "name": name,
                            "roll_no": roll_no,
                            "department": dept,
                            "year": year,
                            "semester": sem,
                            "email": email,
                            "phone": phone,
                            "address": address
                        }
                        
                        students_list.append(new_student)
                        write_db("students.json", students_list)
                        log_activity(f"Added student: {name} ({student_id})", st.session_state.get('username'))
                        st.success(f"Student added successfully! ID: {student_id}")
                    except Exception as e:
                        st.error(f"Failed to add student: {str(e)}")

    with tab3:
        st.subheader("Search & Filter")
        students = read_db("students.json")
        if not students:
            st.info("No data to search.")
        else:
            df = pd.DataFrame(students)
            
            scol1, scol2 = st.columns(2)
            with scol1:
                search_query = st.text_input("Search by Name or Roll No")
            with scol2:
                filter_dept = st.selectbox("Filter by Department", ["All"] + list(df['department'].unique()))
                
            filtered_df = df.copy()
            if search_query:
                filtered_df = filtered_df[
                    filtered_df['name'].str.contains(search_query, case=False, na=False) |
                    filtered_df['roll_no'].str.contains(search_query, case=False, na=False)
                ]
            if filter_dept != "All":
                filtered_df = filtered_df[filtered_df['department'] == filter_dept]
                
            st.dataframe(filtered_df, use_container_width=True)
            
            st.subheader("Manage Existing Student")
            delete_id = st.text_input("Enter Student ID to Delete")
            if st.button("Delete Student", type="primary"):
                try:
                    updated_list = [s for s in students if s.get("student_id") != delete_id]
                    if len(updated_list) < len(students):
                        write_db("students.json", updated_list)
                        log_activity(f"Deleted student ID: {delete_id}", st.session_state.get('username'))
                        st.success("Student deleted successfully!")
                        st.rerun()
                    else:
                        st.warning("Student ID not found.")
                except Exception as e:
                    st.error(f"Error during deletion: {str(e)}")
