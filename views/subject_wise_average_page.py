import pandas as pd
import streamlit as st
import plotly.express as px
import utils

def subject_wise_average(df):
    subject_wise_average = {}
    df = df.fillna(-1)
    nptel_cols = df.columns[(df == -1).any()]
    for col in df.columns[2:-1]:
        if col not in nptel_cols:
            subject_wise_average[col] = df[col].mean()
        else:
            data = df[df[col] != -1][col].mean()
            subject_wise_average[col] = data
    result_df = pd.DataFrame(
        list(subject_wise_average.items()),
        columns = ["subject","average"]
    )
    result_df["average"] = result_df["average"].round()

    return  result_df.sort_values("average",ascending=False).reset_index(drop=True)


def subject_wise_average_plot(df):
    df = subject_wise_average(df)
    df = df.sort_values(df.columns[1])
    fig = px.bar(
    df,x=df.columns[1],
    y=df.columns[0],
    text=df[df.columns[0]].astype(str) + " | " + df[df.columns[1]].astype(str),
    color=df.columns[1],
    color_continuous_scale="cividis",
    orientation="h",
    height=600,
    width=1100 
    )
    fig.update_layout(
    title={
        "text": "Subject-wise Average Score",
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
    
    fig.update_xaxes(visible=False,showticklabels=False)
    fig.update_yaxes(visible=False,showticklabels=False)

    return fig


def subject_wise_average_page():

    df = st.session_state.df

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"

    st.title("⚖ Average Score by Subject")    

    st.subheader("⚖ Average Score by Subject Plot ")
    fig = subject_wise_average_plot(df)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("⚖ Average Score by Subject Data ")
    st.dataframe(subject_wise_average(df).reset_index(drop=True))

    cols = st.columns(2)

    with cols[0]:

        if st.button("Generate Png to ⬇️ Download"):
            img_bytes = fig.to_image(format="png")
            st.download_button(
                label="Download PNG",
                data=img_bytes,
                file_name="subject_wise_average_plot.png",
                mime="image/png"
        )

    with cols[1]:
        
        st.download_button(
            "⬇ Download Data",
            data=subject_wise_average(df).to_csv(index=False),
            file_name="subject_wise_average.csv",
            mime="text/csv"
        )

