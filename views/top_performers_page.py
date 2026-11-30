import pandas as pd
import streamlit as st
import plotly.express as px
import utils

def top_performers(df,n):
    return df.sort_values(df.columns[-1],ascending=False).head(n)
def top_performers_plot(df,n):
    df = top_performers(df,n)
    fig = px.bar(
    df,x=df.columns[-1],
    y=df.columns[0],
    text=df[df.columns[0]].astype(str) + " | " + df[df.columns[-1]].astype(str),
    color=df.columns[-1],
    color_continuous_scale="cividis",
    orientation="h",
    height=600,
    width=1100 
    )
    fig.update_layout(
    title={
        "text": f"Top {n} Performers",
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

    fig.update_yaxes(autorange="reversed")
    
    return fig


def top_performers_page():

    df = st.session_state.df

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"

    st.title("🏆 Top Performers")

    n =st.number_input(
    "🏆 Enter N Performers",
      value=5, 
      placeholder="Type a number 🏆...",
      step=1,
      format = "%d")
    
    if n > df.shape[0]:
        st.warning(f"⚠️ {n} Number students can't generate , Because u have {df.shape[0]} Number of students only")
        return

    st.subheader("🏆 Top Performers Plot ")
    fig = top_performers_plot(df,n)
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("🏆 Top Performers Data ")
    st.dataframe(top_performers(df,n).reset_index(drop=True))

    cols = st.columns(2)

    with cols[0]:

        if st.button("Generate Png to ⬇️ Download"):
            img_bytes = fig.to_image(format="png")
            st.download_button(
                label="Download PNG",
                data=img_bytes,
                file_name="top_performers.png",
                mime="image/png"
        )

    with cols[1]:
        
        st.download_button(
            "⬇ Download Data",
            data=top_performers(df,n).to_csv(index=False),
            file_name="top_performers.csv",
            mime="text/csv"
        )


    


    

