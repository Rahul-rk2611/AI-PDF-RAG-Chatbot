from chains.rag_chain import ask_question

while True:

    q = input("\nQuestion: ")

    if q.lower() == "exit":
        break

    answer = ask_question(q)

    print("\nAnswer:\n")
    print(answer)