from langchain_core.prompts import ChatPromptTemplate
from config.llm import get_llm
from utils.retriever import get_retriever


def ask_question(question: str):
    print("Loading retriever...")
    retriever = get_retriever()

    print("Retrieving documents...")
    docs = retriever.invoke(question)

    print(f"Retrieved {len(docs)} documents")

    context = "\n\n".join(doc.page_content for doc in docs)

    print("Loading Gemini...")
    llm = get_llm()

    prompt = ChatPromptTemplate.from_template("""
You are an AI assistant.

Answer ONLY using the context below.

If the answer is not present in the context, reply:
"I don't know based on the provided document."

Context:
{context}

Question:
{question}

Answer:
""")

    print("Calling Gemini...")

    chain = prompt | llm

    response = chain.invoke(
        {
            "context": context,
            "question": question,
        }
    )

    print("Gemini replied!")

    # Convert Gemini response into plain text
    if isinstance(response.content, str):
        return response.content

    if isinstance(response.content, list):
        text = ""
        for block in response.content:
            if isinstance(block, dict) and block.get("type") == "text":
                text += block.get("text", "")
        return text.strip()

    return str(response)