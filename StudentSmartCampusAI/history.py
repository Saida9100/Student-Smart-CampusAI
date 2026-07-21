import streamlit as st
import pandas as pd
from utils.database import read_db

def render_history_page():
    st.title("📜 Activity History")
    
    st.markdown("Monitor all actions taken within the system.")
    
    history = read_db("history.json")
    if not history:
        st.info("No activity history found.")
    else:
        df = pd.DataFrame(history)
        
        # Reverse the order so newest is first
        df = df.iloc[::-1].reset_index(drop=True)
        
        col1, col2 = st.columns(2)
        with col1:
            search = st.text_input("Search Action or User")
        
        if search:
            df = df[
                df['action'].str.contains(search, case=False, na=False) |
                df['username'].str.contains(search, case=False, na=False)
            ]
            
        st.dataframe(
            df,
            column_config={
                "timestamp": st.column_config.DatetimeColumn("Time", format="D MMM YYYY, h:mm a"),
                "username": st.column_config.TextColumn("User"),
                "action": st.column_config.TextColumn("Action Performed")
            },
            hide_index=True,
            use_container_width=True
        )
