import streamlit as st
# This is a Streamlit app which is meant to teach the client about science.
st.title("BasicScience Home Page.")
st.header("Welcome to BasicScience!")
st.write("BasicScience is a website meant to teach Internet users some basic elements of Science.")
st.info("The references used are given as links or listed at the end of each page.")
st.warning("- **These webpages may be inaccurate due to not being made by a school graduate.**")
st.text("Choose which field of Science you want to focus on.")
st.link_button("Learn some Physics.", "https://www.nist.gov/physics")
st.link_button("Learn some Chemistry.", "https://iupac.org/what-we-do/periodic-table-of-elements/")
st.link_button("Learn some Biology.","https://www.biologyonline.com/")
st.info("*Note that the website data is to be made soon, and pre-existing websites are currently being used.")