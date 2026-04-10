from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

loader = PyPDFLoader("data/thesis.pdf")
pages = loader.load()
print(f"Thesis ingeladen: {len(pages)} pagina's gevonden.")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100,
)
chunks = splitter.split_documents(pages)
print(f"Tekst opgesplitst in {len(chunks)} chunks.")

embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="chroma_db",
)
print(f"Klaar! {len(chunks)} chunks opgeslagen in chroma_db/.")
