from utils.pdf_loader import load_pdf
from utils.splitter import split_documents
from config.embeddings import get_embeddings

from langchain_community.vectorstores import FAISS


PDF_PATH = r"D:\\Intern report RAHUL K.pdf"
VECTOR_DB = "vectorstore"


def main():
    print("Loading PDF...")
    documents = load_pdf(PDF_PATH)

    print(f"Loaded {len(documents)} pages")

    print("Splitting document...")
    chunks = split_documents(documents)

    print(f"Created {len(chunks)} chunks")

    print("Loading embeddings...")
    embeddings = get_embeddings()

    print("Creating FAISS index...")
    db = FAISS.from_documents(chunks, embeddings)

    db.save_local(VECTOR_DB)

    print("\n✅ Vector database created successfully!")
    print(f"Saved to: {VECTOR_DB}")


if __name__ == "__main__":
    main()