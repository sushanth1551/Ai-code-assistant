import streamlit as st
from agents.test_agent import run_test_agent

st.set_page_config(page_title="Test Agent AI", layout="centered")

st.title("🧪 AI Test Agent")
st.write("Generate test cases, edge cases, and mock data using AI")

code_input = st.text_area("Paste your code here:", height=200)

if st.button("Generate Tests"):
    if code_input.strip():
        with st.spinner("Analyzing code..."):
            result = run_test_agent(code_input)

        st.success("Analysis Complete!")

        st.subheader("📋 Output")
        st.text(result)
    else:
        st.warning("Please enter some code.")