import streamlit as st
import fitz # PyMuPDF
import os
from groq import Groq
from dotenv import load_dotenv


# Load environment variable
load_dotenv()

# Get API key
groq_api_key = os.getenv("GROQ_API_KEY")

# Create Groq client
client = Groq(api_key=groq_api_key)


#page setting
st.set_page_config(
    page_title="GenAI PDF Research Assistant",
    page_icon="📄",
    layout="wide"
)

#main heading
st.title("📄 GenAI PDF Research Assistent")

# Small description
st.write(
    "Upload a pdf and get summaries or ask question from document using AI."
)

# PDF uploader
uploaded_file = st.file_uploader(
    "Upload your PDF file",
    type=["pdf"]
)

#check if the file uploaded
if uploaded_file is not None:
    st.success("PDF uploaded successfully")
    st.write("File name", uploaded_file.name)


    # Open PDF
    pdf_document = fitz.open(stream=uploaded_file.read(), filetype="pdf")

    # Store extrated text
    extracted_text = ""

    # Read all pages
    for page in pdf_document:
        extracted_text += page.get_text()

    # Show preview
    st.subheader("Extracter Text Preview")

    st.text_area(
        "PDF Content",
        extracted_text[:2000],  # first 2000 character
        height=300
    )


    # Generate summary button
    if st.button("Generate Summary"):

        with st.spinner("Generating summary...."):

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "system",
                        "content": "you are a helpful PDF summarization assistant."
                    },
                    {
                        "role": "user",
                        "content": f"Summarize this document:\n\n{extracted_text[:8000]}"
                    }
                ]
            )

            summary = response.choices[0].message.content

            st.subheader("AI Summary")

            st.write(summary)

#ask questions from PDF
st.subheader("Ask Questions From PDF")

user_question = st.text_input(
    "Ask something about the uploaded PDF"
)

if st.button("Get Answer"):
    if user_question:
        with st.spinner("Finding answer..."):

            answer_response = client.chat.completions.create(
                model = "llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "system",
                        "content" : (
                            "you are a helpful assistant. "
                            "Answer questions only based on the provided document. "
                        )
                    },
                    {
                        "role": "user",
                        "content": (
                            f"document:\n{extracted_text[:8000]}\n\n"
                            f"question:\n{user_question}"
                        )
                    }
                ]
            )

            answer = answer_response.choices[0].message.content

            st.subheader("Answer")

            st.write(answer)


