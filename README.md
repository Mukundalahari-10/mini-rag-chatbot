Mini RAG PDF Chatbot
A simple PDF question-answering application built using Python and Streamlit.
Project Overview

Mini RAG PDF Chatbot allows users to upload PDF documents and ask questions based on their content. It retrieves the most relevant text from the uploaded PDF using TF-IDF and Cosine Similarity.

Technologies Used

- Python
- Streamlit
- PyPDF
- Scikit-learn
- TF-IDF
- Cosine Similarity

Features

- Upload PDF documents
- Extract text from PDFs
- Split text into chunks
- Retrieve relevant content based on user questions
- Display the most relevant text

Installation

1. Clone the repository:
   
   "git clone https://github.com/Mukundalahari-10/mini-rag-chatbot.git"

2. Install dependencies:
   
   "pip install -r requirements.txt"

3. Run the application:
   
   "streamlit run app.py"

Project Structure

mini-rag-chatbot/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore

Note

This is a beginner-friendly retrieval-based PDF chatbot. It retrieves relevant text using TF-IDF and does not generate answers using an LLM.

Author

Mukundalahari
