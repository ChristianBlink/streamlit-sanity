import streamlit as st, sys, platform
st.set_page_config(page_title="Sanity Check", page_icon="✅")
st.title("✅ Streamlit deploy sanity check")
st.write("If you can see this page, your Streamlit deployment is working.")
st.write("Python:", sys.version)
st.write("Platform:", platform.platform())
st.write("Streamlit version:", st.__version__)
