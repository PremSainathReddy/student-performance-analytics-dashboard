import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st


def read_data(source):
    df = pd.read_csv(source)
    renamed_cols = [col.strip().lower().replace(" ","_") for col in df.columns]
    df.columns = renamed_cols
    return df

def pivot_sem_df(df):
    selected_df = df.pivot_table(
    index=[df.columns[0], df.columns[1], df.columns[-1]],
    columns=df.columns[3],
    values=df.columns[-3],
    aggfunc="first"
    ).reset_index()
    renamed_cols = [col.strip().replace("_"," ").title() for col in selected_df.columns]
    selected_df.columns=renamed_cols
    ordered_columns = [col for col in selected_df.columns if col != "Sgpa"]
    ordered_columns.append("Sgpa")
    selected_df=selected_df[ordered_columns]
    selected_df.columns.name = None
    selected_df.fillna(-1,inplace=True)
    selected_df[selected_df.columns[2:]] = selected_df[selected_df.columns[2:]].apply(pd.to_numeric, errors="coerce")
    return selected_df


def calculate_clear_status(df):
    temp_df = df.copy()
    subject_cols = df.columns[2:-1]
    temp_df['not_clear'] = df[subject_cols].eq(0).any(axis=1)

    total_students = len(temp_df)
    not_clear_count = temp_df['not_clear'].sum()
    all_clear_count = total_students - not_clear_count

    all_clear_percentage = round((all_clear_count / total_students) * 100, 2)
    not_clear_percentage = round((not_clear_count / total_students) * 100, 2)

    return {
        "all_clear_percentage": all_clear_percentage,
        "not_clear_percentage": not_clear_percentage
    }

def mark_download_done():
    st.session_state.download_new = False
    st.session_state.ask_filename = False

def download_button():
    if st.button("⬇ Download Data"):
        st.session_state.ask_filename = True
        st.session_state.download_new = True

    if st.session_state.ask_filename and st.session_state.download_new:

        file_name = st.text_input(
                        "Enter file name (press Enter)","Student_Details",
                        key="file_name"
        )

        if file_name.strip() != "":
            csv_data = st.session_state.df.to_csv(index=False)

            st.download_button(
                        label="📥 Save File",
                        data=csv_data,
                        file_name=f"{file_name}.csv",
                        mime="text/csv",
                        on_click=mark_download_done()
            )