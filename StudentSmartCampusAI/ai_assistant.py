import streamlit as st
import pandas as pd
import random
from utils.database import read_db
from utils.helper import log_activity

def generate_insights(df):
    """Simulates AI insights generation based on data."""
    if df.empty:
        return "Not enough data to generate insights."
    
    total = len(df)
    depts = df['department'].value_counts()
    top_dept = depts.index[0]
    return f"The campus currently manages {total} students. The highest concentration is in the {top_dept} department ({depts.iloc[0]} students). It's recommended to allocate more resources to {top_dept}."

def attendance_prediction(student_name, dept):
    """Simulates a basic heuristic-based prediction."""
    factors = ["High", "Medium", "Low"]
    prob = random.randint(60, 98)
    return f"**{student_name}** ({dept}): Estimated attendance probability next week is **{prob}%**. Risk level: **{random.choice(factors)}**."

def render_ai_page():
    st.title("🤖 AI Assistant")
    st.markdown("Get intelligent insights and basic predictive analytics for campus management.")
    
    tab1, tab2, tab3 = st.tabs(["Smart Insights", "Attendance Prediction", "AI Search"])
    
    students = read_db("students.json")
    
    with tab1:
        st.subheader("Campus Analytics Summary")
        if not students:
            st.info("Add students to generate insights.")
        else:
            df = pd.DataFrame(students)
            if st.button("Generate Smart Summary", type="primary"):
                with st.spinner("Analyzing campus data..."):
                    insight = generate_insights(df)
                    st.markdown(f"""
                    <div class="custom-card" style="background: linear-gradient(135deg, #e0c3fc 0%, #8ec5fc 100%);">
                        <h4 style="color: #2b3674;">💡 AI Insight</h4>
                        <p style="color: #2b3674;">{insight}</p>
                    </div>
                    """, unsafe_allow_html=True)
                    log_activity("Generated AI Insight", st.session_state.get('username'))

    with tab2:
        st.subheader("Attendance Prediction Engine")
        st.write("Predict likelihood of student attendance based on historical patterns (Simulated).")
        
        if not students:
            st.info("Add students first.")
        else:
            student_names = [s['name'] for s in students]
            selected = st.selectbox("Select Student to Analyze", student_names)
            
            if st.button("Run Prediction Model"):
                with st.spinner("Processing data..."):
                    selected_student = next(s for s in students if s['name'] == selected)
                    prediction = attendance_prediction(selected, selected_student['department'])
                    st.info(prediction)
                    log_activity(f"Ran AI Prediction for {selected}", st.session_state.get('username'))

    with tab3:
        st.subheader("Semantic Search Simulation")
        query = st.text_input("Ask a question (e.g., 'Who is in Computer Science?')")
        
        if st.button("Search"):
            if "computer science" in query.lower():
                res = [s for s in students if s['department'].lower() == "computer science"]
                if res:
                    st.success(f"Found {len(res)} students in Computer Science.")
                    st.dataframe(pd.DataFrame(res)[['name', 'roll_no', 'year']])
                else:
                    st.warning("No students found.")
            else:
                st.info("Basic keyword matching active. For advanced NLP, integration with OpenAI/LLM is recommended. Try asking about 'Computer Science'.")
