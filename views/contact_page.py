import streamlit as st

def contact_page():

    st.title("ℹ️ About Us")

    st.markdown("---")

    st.subheader("👋 About Me")

    st.write("""
    Building scalable solutions at the intersection of **Data Analytics**, **Machine Learning**, and **Real-world Automation**.
    """)

    st.write("""
    I am **Prem Sainath Reddy**, a Computer Science Engineering student with strong interests in 
    Data Analytics, Machine Learning, and Data Science.

    I focus on building practical projects that apply web scraping, automation, and predictive modeling 
    to solve academic and industry-related challenges. I also use Plotly Express to create interactive 
    visualizations that turn complex datasets into clear, actionable insights.
    """)


    st.markdown("---")

    st.subheader("📊 About This Project")
    st.write("""
    The **Student Performance Analytics Dashboard** is designed to automate the collection and analysis 
    of student examination results. It supports both normal and lateral entry students, performs 
    parallel scraping for efficiency, and transforms raw academic data into actionable insights.
    
    The dashboard integrates **Plotly Express** for interactive visualizations, enabling clear 
    and dynamic representation of student performance metrics. This project demonstrates how 
    modern data tools can enhance academic administration and decision-making.
    """)

    st.markdown("---")

    st.subheader("🚀 Technologies Used")
    st.markdown("""
    - Python  
    - Streamlit  
    - Playwright (Headless Web Scraping)  
    - BeautifulSoup  
    - Pandas  
    - Asyncio  
    - Plotly Express (Interactive Graphs) 
    """)

    st.markdown("---")

    st.subheader("🔗 Connect With Me")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("💻 **GitHub**")
        st.markdown("[Visit GitHub](https://github.com/PremSainathReddy)")

        st.markdown("💼 **LinkedIn**")
        st.markdown("[Visit LinkedIn](https://www.linkedin.com/in/thisdataguy/)")

    with col2:
        st.markdown("📧 **Gmail**")
        st.markdown("premsainathreddy1234@gmail.com")

        st.markdown("🎓 **College Mail**")
        st.markdown("23ata05205@gpcet.ac.in")

    st.markdown("---")
    st.caption("© 2026 | Student Result Analytics Project | Developed by Prem Sainath Reddy")

