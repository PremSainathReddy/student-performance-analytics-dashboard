import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd
import numpy as np
import plotly.express as px
import utils
from views.home_page import home_page
from views.top_performers_page import top_performers_page
from views.bottom_performers_page import bottom_performers_page
from views.student_details_page import student_details_page
from views.sgpa_summary_page import sgpa_summary_page
from views.subject_wise_top_page import subject_wise_top_page
from views.subject_wise_average_page import subject_wise_average_page
from views.pass_fail_overview_page import pass_fail_overview_page
from views.data_web_page import data_web_page
from views.contact_page import contact_page

st.set_page_config(page_title="Student Performance Analytics Dashboard",page_icon="📊",layout="centered",
    initial_sidebar_state="collapsed")



if "page"  not in st.session_state:
    st.session_state.page = "web"

if "uploaded" not in st.session_state:
    st.session_state.uploaded = False

if "df" not in st.session_state:
    st.session_state.df = None

NAV_PAGES = ["home", "web", "contact"]

if st.session_state.page in NAV_PAGES:

    default_index = NAV_PAGES.index(st.session_state.page)

    selected = option_menu(
        menu_title=None,
        options=["Home", "Web Scraper", "Contact"],
        icons=["house", "globe", "envelope"],
        orientation="horizontal",
        default_index=default_index,
        key="top_nav"
    )

    page_map = {
        "Home": "home",
        "Web Scraper": "web",
        "Contact": "contact"
    }

    if page_map[selected] != st.session_state.page:
        st.session_state.page = page_map[selected]



# Page routing
if st.session_state.page =="home":
    home_page()


elif st.session_state.page == "web":
    data_web_page()
    
    
elif st.session_state.page == "top_performers":
    top_performers_page()
    
    
elif st.session_state.page == "bottom_performers":
    bottom_performers_page()


elif st.session_state.page == "student_details":
    student_details_page()

elif st.session_state.page == "sgpa_summary":
    sgpa_summary_page()

elif st.session_state.page == "subject_wise_top":
    subject_wise_top_page()

elif st.session_state.page == "subject_wise_average":
    subject_wise_average_page()

elif st.session_state.page == "pass_fail_overview":
    pass_fail_overview_page()

elif st.session_state.page == "contact":
    contact_page()
        

with st.sidebar:
    st.title("📌 Navigation")

    if st.button("🏠 Home") and st.session_state.uploaded:
        st.session_state.page = "home"
    if st.button("🏆 Top Performers") and st.session_state.uploaded:
        st.session_state.page = "top_performers"
    if st.button("📉 Bottom Performers") and st.session_state.uploaded:
        st.session_state.page = "bottom_performers"
    if st.button("👨‍🎓 Student Details") and st.session_state.uploaded:
        st.session_state.page = "student_details"
    if st.button("📊 SGPA Summary") and st.session_state.uploaded:
        st.session_state.page = "sgpa_summary"
    if st.button("🥇 Top Score by Subject") and st.session_state.uploaded:
        st.session_state.page = "subject_wise_top"
    if st.button("⚖ Average Score by Subject") and st.session_state.uploaded:
        st.session_state.page = "subject_wise_average"
    if st.button("✅ ❌ Pass–Fail Overview") and st.session_state.uploaded:
        st.session_state.page = "pass_fail_overview"

    








