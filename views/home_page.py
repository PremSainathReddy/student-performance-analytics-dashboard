import pandas as pd
import streamlit as st
import utils
from streamlit_option_menu import option_menu
def home_page():

        if st.session_state.uploaded and st.session_state.df is not None:
               
            st.title("🎓 Student Performance Analytics Dashboard")

            pivot_df = st.session_state.df

            clear_status = utils.calculate_clear_status(pivot_df)

            m1, m2, m3 = st.columns(3)

            m1.metric(
                        "Total Students",
                        f"{pivot_df.shape[0]} Students",
                        width="content",
                    )
            
            m2.metric(
                        "Pass Percentage %",
                        f"{clear_status['all_clear_percentage']:0.1f} %",
                        width="content",
                        delta = "+ Pass" if clear_status["all_clear_percentage"] >= 50 else "- Low"
                    )
            
            m3.metric(
                        "Fail Percentage %",
                        f"{clear_status['not_clear_percentage']:0.1f} %",
                        width="content",
                        delta = "- Fail" if clear_status["not_clear_percentage"] > 0 else "+ Good"
                    )
            
            left, right = st.columns([2.9, 1.1]) 

            with left:

                c1, c2 = st.columns(2)

                if c1.button("Top Performers",key = "top_performers", use_container_width=True,icon="🏆",type="tertiary"):
                        st.session_state.page = "top_performers"

                if c2.button("Bottom Performers",key="bottom_performers", use_container_width=True,icon="📉",type="tertiary"):
                        st.session_state.page = "bottom_performers"

                c3,c4 = st.columns(2)

                if c3.button("Student Details",key="student_details", use_container_width=True,icon="👨‍🎓",type="tertiary"):
                        st.session_state.page = "student_details"

                if c4.button("SGPA Summary",key="sgpa_summary", use_container_width=True,icon="🥇",type="tertiary"):
                        st.session_state.page = "sgpa_summary"

                c5,c6 = st.columns(2)

                if c5.button("Top Score by Subject",key="subject_wise_top",use_container_width=True, icon="🥇",type="tertiary"):
                        st.session_state.page = "subject_wise_top"
                
                if c6.button("Average Score by Subject",key="subject_wise_average", use_container_width=True, icon="⚖",type="tertiary"):
                        st.session_state.page = "subject_wise_average"

                if st.button("Pass–Fail Overview",key="Pass–Fail Overview",use_container_width=True ,icon="💯",type="tertiary"):
                        st.session_state.page = "pass_fail_overview"

            with right:
                st.metric(
                            "Max SGPA",
                            f"{pivot_df[pivot_df.columns[-1]].max():0.1f} SGPA",
                        width="content",
                            )
                
                st.metric(
                            "Average SGPA",
                            f"{pivot_df[pivot_df.columns[-1]].mean():0.1f} SGPA",
                        width="content",
                            )
                
                st.metric(
                            "Min SGPA",
                            f"{pivot_df[pivot_df.columns[-1]].min():0.1f} SGPA",
                        width="content",
                            )
                
        else : 
            st.warning("⚠️ Data is NOT Loaded, Please Provide Data")