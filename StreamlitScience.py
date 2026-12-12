import streamlit as st
# This is a Streamlit app which is meant to teach the client about science.
st.title("BasicScience Home Page.")
st.header("Welcome to BasicScience!")
st.write("BasicScience is a website meant to teach Internet users some basic elements of Science.")
st.info("The references used are not given as links or listed at the end of each page yet, but they will be.")
st.warning("- **These webpages may be inaccurate due to not being made by a school graduate.**")
st.text("Choose which field of Science you want to focus on.")
st.link_button("Learn some Physics.", "https://basicscience-physics.streamlit.app/")
st.link_button("Learn some Chemistry.", "https://basicscience-chemistry.streamlit.app/")
st.link_button("Learn some Biology.","https://basicscience-biology.streamlit.app/")