import streamlit as st
from pypdf import PdfReader

st.title("AI Resume Assistant")

uploaded_file = st.file_uploader("Upload your resume PDF", type=["pdf"])

if uploaded_file is not None:
    reader = PdfReader(uploaded_file)

    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    st.subheader("Extracted Resume Text")
    st.text_area("Resume Content", text, height=400)