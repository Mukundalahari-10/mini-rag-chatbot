import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.title("📄 Mini RAG PDF Chatbot")
st.write("Upload a PDF and ask questions about it!")

uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

if uploaded_file:
    reader = PdfReader(uploaded_file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    chunks = [
        text[i:i + 500]
        for i in range(0, len(text), 500)
        if text[i:i + 500].strip()
    ]

    st.success("PDF uploaded successfully!")

    question = st.text_input("Ask a question about your PDF")

    if question and chunks:
        vectorizer = TfidfVectorizer()
        vectors = vectorizer.fit_transform(chunks + [question])

        scores = cosine_similarity(
            vectors[-1],
            vectors[:-1]
        )[0]

        best_index = scores.argmax()
        answer = chunks[best_index]

        st.subheader("Relevant Answer")
        st.write(answer)
        