from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.prompts import ChatPromptTemplate

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vectorstore = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings,
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

PROMPT_TEMPLATE = """You are a helpful assistant that answers questions about
a master's thesis on Tense Information Logic.

Use ONLY the following context to answer the question. If the context does not
contain enough information to answer, say so honestly.

Context:
{context}

Question: {question}

Answer:"""

prompt = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

while True:
    question = input("Vraag: ")
    if question.lower() in ("quit", "exit", "q"):
        break

    try:
        docs = retriever.invoke(question)
        context = "\n\n---\n\n".join(doc.page_content for doc in docs)

        messages = prompt.format_messages(context=context, question=question)
        response = llm.invoke(messages)

        print(f"\nAntwoord: {response.content}")
        print(f"\n(Gebaseerd op {len(docs)} chunks uit de thesis)\n")
    except Exception as e:
        print(f"\nError: {e}\n")