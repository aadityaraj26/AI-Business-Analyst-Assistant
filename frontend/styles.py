import streamlit as st


def load_css():

    st.markdown(
        """
        <style>

        .block-container{
            padding-top:2rem;
            padding-left:3rem;
            padding-right:3rem;
        }

        footer{
            visibility:hidden;
        }

        #MainMenu{
            visibility:hidden;
        }

        .stButton>button{
            width:100%;
            height:52px;
            border-radius:10px;
            font-size:17px;
            font-weight:600;
        }

        .stTextInput input{
            border-radius:10px;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )