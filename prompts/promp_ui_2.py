import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
from langchain_core.prompts import load_prompt

# Load environment variables
load_dotenv()

# Get Groq API key
api_key = os.getenv("GROQ_API_KEY")

# Initialize Streamlit app
st.title("Research Paper Summarizer (Groq Model)")

# Input selections
paper_input = st.selectbox(
    "Select Research Paper Name",
    [
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis"
    ]
)

style_input = st.selectbox(
    "Select Explanation Style",
    ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"]
)

length_input = st.selectbox(
    "Select Explanation Length",
    ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"]
)

# Load your prompt template
template = load_prompt("prompts/template.json")

if st.button("Summarize") and api_key:
    client = Groq(api_key=api_key)

    prompt_text = template.format(
        paper_input=paper_input,
        style_input=style_input,
        length_input=length_input
    )

    with st.spinner("Generating summary..."):
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": prompt_text}
            ]
        )

        st.write(completion.choices[0].message.content)
