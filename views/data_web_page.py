import streamlit as st
from streamlit_option_menu import option_menu
from scrapper import web_scrapper
import pandas as pd
import utils

def data_web_page():

    if "data_source" not in st.session_state:
        st.session_state.data_source = "Data Upload"
    
    if "ask_filename" not in st.session_state:
        st.session_state.ask_filename = False

    if "download_done" not in st.session_state:
        st.session_state.download_done = False

    if "file_name" not in st.session_state:
        st.session_state.file_name = ""

    st.segmented_control(
    label="Select Data Source",
    options=["Data Upload", "Web Scraper"],
    key = "data_source"
    )

    if st.session_state.data_source == "Data Upload":
    
        st.subheader("📥 Upload Student Data")

        if st.session_state.uploaded and st.session_state.df is not None:

            if st.button("🔄 Upload new file"):
                st.session_state.uploaded = False
                st.session_state.df = None
                st.rerun()

            st.success("✅ Data already uploaded")
            st.dataframe(st.session_state.df, use_container_width=True)

            return

        st.subheader("Upload data file (CSV / Excel)")

        FORMAT_1 = ['roll_no', 'student_name', 'subject_code', 'subject_name', 'credits', 'grade', 'grade_points', 'result', 'sgpa']
        FORMAT_2 = ['Roll No', 'Student Name', 'Subject Code', 'Subject Name', 'Credits', 'Grade', 'Grade Points', 'Result', 'Sgpa']


        uploaded_file = st.file_uploader(
                "Choose a CSV or Excel file",
                type=["csv", "xlsx"]
            )

        if uploaded_file is not None:

                try:

                    if uploaded_file.name.endswith(".csv"):
                        df = pd.read_csv(uploaded_file)
                    else:
                        df = pd.read_excel(uploaded_file)


                    columns = list(df.columns
                        .str.strip()
                        .str.lower()
                        .str.replace(" ", "_"))

                    if (columns == FORMAT_1) or (columns == FORMAT_2):
                        st.success("✅ File uploaded successfully! Columns are valid.")
                        st.session_state.df = utils.pivot_sem_df(df)
                        st.session_state.uploaded = True
                        st.dataframe(st.session_state.df, use_container_width=True)
                        

                    else:
                        df.columns = columns
                        first_col = columns[0] in ["roll_no","Roll No"]
                        second_col = columns[1] in [ "student_name","Student Name"]
                        middle_cols = columns[2:-1]
                        last_col = columns[-1]

                        middle_numeric = all(
                            pd.api.types.is_numeric_dtype(df[col])
                            for col in middle_cols
                        )

                        sgpa_numeric = pd.api.types.is_numeric_dtype(df[df.columns[-1]])

                        if (
                            first_col
                            and second_col
                            and last_col
                            and middle_cols
                            and middle_numeric
                            and sgpa_numeric
                        ):
                            st.success("✅ Valid STRUCTURED subject-wise format detected")
                            df.columns =  [col.strip().replace("_"," ").title() for col in df.columns]
                            st.session_state.df = df
                            st.session_state.uploaded = True
                            st.dataframe(st.session_state.df, use_container_width=True)

                        else:
                            st.warning("⚠️ Data is NOT in structured format")
                            st.info(f"Detected columns: {columns}")

                except Exception as e:
                    st.error(f"❌ Error reading file: {e}")
    
    else:
        if st.session_state.uploaded and st.session_state.df is not None:

            if st.button("🔄 Scrape new file"):
                st.session_state.uploaded = False
                st.session_state.df = None
                st.session_state.scraped_df = None
                st.rerun()

            st.success("✅ Data already Scrapped")
            st.dataframe(st.session_state.df, use_container_width=True)

            utils.download_button()
            return
        web_scrapper()


