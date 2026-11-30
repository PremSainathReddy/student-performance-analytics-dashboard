import pandas as pd
import streamlit as st
import plotly.express as px
import utils

def student_details(df,roll):
    return df[df[df.columns[0]]==roll]

def student_details_plot(df,roll):
    df = student_details(df,roll)
    df = df.T.iloc[2:-1].reset_index()
    df.columns = ["subject","points"]
    df["points"] = pd.to_numeric(df["points"], errors="coerce")
    df = df[df.points != -1]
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
        "text": "Detailed Subject wise Grade Points ",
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

    fig.update_xaxes(visible=False,showticklabels=False)
    return fig




def student_details_page():

    df = st.session_state.df

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"

    st.title("👨‍🎓 Student Details")

    roll_input = st.text_input(
    "Enter Roll Number",
    placeholder="Example: 23ATA....."
    )
    roll_input = roll_input.replace(" ","").strip().upper()

    if roll_input:

        if roll_input in df[df.columns[0]].astype(str).values:

            st.subheader("👨‍🎓 Student Details Plot ")
            fig = student_details_plot(df,roll_input)
            st.plotly_chart(fig, use_container_width=True)

            st.subheader("👨‍🎓 Student Details Data ")
            st.dataframe(student_details(df,roll_input).reset_index(drop=True))

            cols = st.columns(2)

            with cols[0]:

                if st.button("Generate Png to ⬇️ Download"):
                    img_bytes = fig.to_image(format="png")
                    st.download_button(
                        label="Download PNG",
                        data=img_bytes,
                        file_name="student_details_plot.png",
                        mime="image/png"
                )

            with cols[1]:
                
                st.download_button(
                    "⬇ Download Data",
                    data=student_details(df,roll_input).to_csv(index=False),
                    file_name="student_details.csv",
                    mime="text/csv"
                )

        else:
            st.warning(f"⚠️ Roll Number {roll_input} not found")


        


        

