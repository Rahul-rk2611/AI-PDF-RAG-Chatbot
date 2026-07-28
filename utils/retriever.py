from langchain_community.vectorstores import FAISS
from config.embeddings import get_embeddings


VECTOR_DB = "vectorstore"


def get_retriever():
    embeddings = get_embeddings()

    db = FAISS.load_local(
        VECTOR_DB,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return db.as_retriever(
        search_kwargs={"k": 3}
    )