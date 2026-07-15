import streamlit as st
from google import genai
client=genai.Client(api_key="AQ.Ab8RN6JVSKcpaeN28ZLX8bOJgUyTxD9R0JKfzo0ZtowS4jtxNQ")
st.title("AI tutor")
question=st.text_input("Enter question")
subject=st.selectbox(
    "Choose subject",
[
    "Python Programming",
    "Machine Learning",
    "Mathematics"
])

level=st.selectbox(
    "Student level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)
if st.button("explain"):
    prompt=f"""
    You are an expert tutor
    subject:{subject}
    student level:{level}
    question:{question}
    Teaching Instructions:
    Explain step by step
    Use simple language
    Given 3 examples
"""
    response=client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt)
    st.write(response.text)
    