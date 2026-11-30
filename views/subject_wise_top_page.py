import pandas as pd
import streamlit as st
import plotly.express as px
import utils

def subject_wise_top(df):
    subject_wise_top = {}
    for col in df.columns[2:-1]:
       subject_wise_top[col] =  df[col].max()
    result_df = pd.DataFrame(
        list(subject_wise_top.items()),
        columns = ["Subject","top_point"]
    )
    return result_df


def subject_wise_top_plot(df):
    df = subject_wise_top(df)
    df = df.sort_values(by=[df.columns[1], df.columns[0]],
    ascending=[True, False])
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
        "text": "Subject-wise Top Score",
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


def subject_wise_top_page():

    df = st.session_state.df

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"

    st.title("🥇 Top Score by Subject")    

    st.subheader("🏆 Top Score by Subject Plot ")
    fig = subject_wise_top_plot(df)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("🏆 Top Score by Subject Data ")
    st.dataframe(subject_wise_top(df).reset_index(drop=True))

    cols = st.columns(2)

    with cols[0]:

        if st.button("Generate Png to ⬇️ Download"):
            img_bytes = fig.to_image(format="png")
            st.download_button(
                label="Download PNG",
                data=img_bytes,
                file_name="subject_wise_top_plot.png",
                mime="image/png"
        )

    with cols[1]:
        
        st.download_button(
            "⬇ Download Data",
            data=subject_wise_top(df).to_csv(index=False),
            file_name="subject_wise_top.csv",
            mime="text/csv"
        )


    


    

