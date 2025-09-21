import streamlit as st

st.title("AI-Powered Misinformation Detector Prototype")


user_input = st.text_area("Paste suspicious text here:")

if st.button("Analyze"):
    
    if "fake" in user_input.lower():
        result = "Likely Misinformation"
    else:
        result = "Seems Legitimate"
    st.write("Detection Result:", result)

    
    st.write("Explanation: This text contains keywords commonly found in misinformation.")  


st.write("Micro-Lesson: Always verify sources before sharing content.")
