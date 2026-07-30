import streamlit as st


def render_sidebar():

    with st.sidebar:

        st.title("📊 AI BA Assistant")

        st.markdown("---")

        st.markdown("### Navigation")

        st.write("🏠 Dashboard")
        st.write("📈 Analytics")
        st.write("🧠 AI Insights")
        st.write("⚙ Settings")

        st.markdown("---")

        st.caption("Version 1.0")