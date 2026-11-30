import pandas as pd
import streamlit as st
import plotly.express as px
import utils

def sgpa_description(df):
    temp = df[df.columns[-1]].describe()[["min", "25%", "50%", "75%", "mean", "max"]]
    text = ""
    for col in temp.index:
        text += f"- **{col}** : {round(temp.loc[col], 2)}\n\n"

    return text

def sgpa_summary(df):
    
    return f"""
        - **SGPA < 5** : {df[df[df.columns[-1]] < 5].shape[0]}
        - **5 ≤ SGPA < 6** : {df[(df[df.columns[-1]] >= 5) & (df[df.columns[-1]] < 6)].shape[0]}\n
        - **6 ≤ SGPA < 7** : {df[(df[df.columns[-1]] >= 6) & (df[df.columns[-1]] < 7)].shape[0]}\n
        - **7 ≤ SGPA < 8** : {df[(df[df.columns[-1]] >= 7) & (df[df.columns[-1]] < 8)].shape[0]}\n
        - **8 ≤ SGPA < 9** : {df[(df[df.columns[-1]] >= 8) & (df[df.columns[-1]] < 9)].shape[0]}\n
        - **9 ≤ SGPA < 10** : {df[(df[df.columns[-1]] >= 9) & (df[df.columns[-1]] < 10)].shape[0]}
        """

def generate_sgpa_report(df):
    summary = sgpa_summary(df)
    description = sgpa_description(df)

    report = f"""
    SGPA SUMMARY REPORT
    ==================

    {summary}

    SGPA DESCRIPTION
    ================
    {description}
    """
    return report




def sgpa_summary_page():

    df = st.session_state.df

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"

    st.title("🥇 SGPA Summary")

    with st.container():
        cols = st.columns(2)

        with cols[0]:
            st.subheader("📝 SGPA Summary")

            st.markdown(sgpa_summary(df))

        with cols[1]:
            st.subheader("🖋 SGPA Description")

            st.markdown(sgpa_description(df))

    report_text = generate_sgpa_report(df)

    st.download_button(
        label="📄 Download SGPA Report",
        data=report_text,
        file_name="sgpa_report.txt",
        mime="text/plain"
    )





    


    

