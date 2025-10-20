import streamlit as st
from groq import Groq

st.title("Quick Paper Summarizer")

api_key = st.text_input("Enter Groq API Key", type="password")
paper = st.text_input("Enter paper title")

if st.button("Summarize") and api_key and paper:
    client = Groq(api_key=api_key)
    
    with st.spinner("Generating summary..."):
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{
                "role": "user", 
                "content": f"Summarize '{paper}' research paper briefly"
            }]
        )
        
        st.write(completion.choices[0].message.content)