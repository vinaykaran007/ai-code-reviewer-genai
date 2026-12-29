# Streamlit UI to accept user code written in python
# Author - vinay 

import streamlit as st
from ai_code_analyzer import analyze_code_with_llm

# Add Font Awesome Library (only needs to be added once)
# Used to add comment icon in - st.markdown("### <i class='fas fa-comment-dots'></i>An AI Code Reviewer", unsafe_allow_html=True)

st.markdown(
    """
    <head>
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
    </head>
    """, unsafe_allow_html=True
)

st.set_page_config(page_title="An AI Code Reviewer", layout="wide")
#st.title("An AI Code Reviewer")
st.markdown("### <i class='fas fa-comment-dots'></i>An AI Code Reviewer", unsafe_allow_html=True)

# User input section
code_input = st.text_area("Enter your python code here:", height=200)

#st.write("You entered:", code_input)

if st.button("Generate"):
    if not code_input.strip():
        st.warning("Please enter your Python code first.")
    else:
        with st.spinner("Analyzing your code..."):
            try:
                result = analyze_code_with_llm(code_input)
                st.markdown("### 🔍 AI Review Results")
                st.markdown(result)
            except Exception as e:
                st.error(f"Error: {str(e)}")

