import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

st.title("Small Chat_bot first")

# Get API key from .env file (with fallback to user input)
api_key = os.getenv("GROQ_API_KEY")

paper = st.text_input("Ask you question")

if st.button("Summarize") and api_key and paper:
    client = Groq(api_key=api_key)
    
    with st.spinner("Generating summary..."):
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[               # <-- fixed: should be 'messages', not 'message'
                {"role": "user", "content": paper}
            ]
        )
        
        st.write(completion.choices[0].message.content)
