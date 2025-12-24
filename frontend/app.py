import streamlit as st
import requests

st.set_page_config("Online Compiler", layout="wide")
st.title("🧑‍💻 Online Compiler")

language = st.selectbox(
    "Select Language",
    ["python", "c", "cpp", "java"]
)

code = st.text_area("Code", height=300)
user_input = st.text_area("Input", height=120)

if st.button("Run 🚀"):
    res = requests.post(
        "http://localhost:8000/run",
        json={
            "language": language,
            "code": code,
            "input": user_input
        }
    ).json()

    st.subheader("Output")
    st.code(res["output"] if res["output"] else "No Output")

    st.subheader("Errors")
    st.code(res["error"] if res["error"] else "No Errors")
