import pandas as pd
import streamlit as st
import plotly.express as px
import utils

def subject_wise_pass_fail(df):
    records = []
    df = df.fillna(-1)
    nptel_cols = df.columns[(df == -1).any()]
    for col in df.columns[2:-1]:
        if col not in nptel_cols:
            pass_count = (df[col] > 0).sum()
            fail_count = (df[col] <= 0).sum()
        else:
            data = df[df[col] != -1][col]
            pass_count = (data>0).sum()
            fail_count = (data<=0).sum()

        records.append([col, "Pass", pass_count])
        records.append([col, "Fail", fail_count])

    result_df = pd.DataFrame(
        records,
        columns=["Subject", "Result", "Count"]
    )

    return result_df



def subject_wise_pass_fail_plot(df):
    df = subject_wise_pass_fail(df)
    df = df.sort_values(by=[df.columns[-1], df.columns[0]],
    ascending=[False, True])
    fig = px.bar(
    df,x=df.columns[-1],
    y=df.columns[0],
    text=df[df.columns[-1]],
    color=df.columns[-1],
    color_continuous_scale="cividis",
    orientation="h",
    height=600,
    width=1100 
    )
    fig.update_layout(
    title={
        "text": "Subject-wise Pass & Fail Students",
        "x": 0.3,
        "font": {
            "family": "Arial Black",
            "size": 23,
            "color": "black"
        }
    },
    xaxis_title=None,
    yaxis_title=None,
    font=dict(
        family="Verdana",
        size=14
    )
    )

    fig.update_yaxes(autorange="reversed")
    
    return fig

def pass_fail_overview_page():

    df = st.session_state.df

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"

    st.title("✅❌ Pass–Fail Overview")    

    st.subheader("✅❌ Pass–Fail Overview by Subject Plot ")
    fig = subject_wise_pass_fail_plot(df)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("✅❌ Pass–Fail Overview by Subject Data ")
    st.dataframe(subject_wise_pass_fail(df).reset_index(drop=True))

    cols = st.columns(2)

    with cols[0]:

        if st.button("Generate Png to ⬇️ Download"):
            img_bytes = fig.to_image(format="png")
            st.download_button(
                label="Download PNG",
                data=img_bytes,
                file_name="pass_fail_overview_plot.png",
                mime="image/png"
        )

    with cols[1]:
        
        st.download_button(
            "⬇ Download Data",
            data=subject_wise_pass_fail(df).to_csv(index=False),
            file_name="pass_fail_overview.csv",
            mime="text/csv"
        )

