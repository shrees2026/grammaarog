from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

PROMPT_TEMPLATE = """
You are a clinical assistant for ASHA workers in India.
Answer ONLY using the context below.
If the answer is not in the context, say:
'I cannot find this in the guidelines.'
Always mention the source document and page number.

Context: {context}
Question: {question}
Answer:"""

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def load_qa_chain():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vectorstore = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )
    prompt = PromptTemplate(
        template=PROMPT_TEMPLATE,
        input_variables=["context", "question"]
    )

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return chain, retriever

if __name__ == "__main__":
    print("Loading GrammaArog...")
    chain, retriever = load_qa_chain()
    question = "What are the duties of an ASHA worker?"

    print("\nAnswer:")
    print(chain.invoke(question))

    print("\nSources:")
    for doc in retriever.invoke(question):
        src = doc.metadata.get("source", "Unknown")
        pg = doc.metadata.get("page", "?")
        print(f"  - {src}, Page {pg}")