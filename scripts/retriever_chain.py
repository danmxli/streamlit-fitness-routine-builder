import os
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_template(
    "Use the following context to answer the question.\n\n"
    "Context:\n{context}\n\n"
    "Question:\n{question}"
)
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def create_qa_chain():
    """
    Creates and returns a RetrievalQA chain for the fitness exercises.
    """
    if "OPENAI_API_KEY" not in os.environ:
        print("Error: OPENAI_API_KEY environment variable not set.")
        return None

    # initialize embedding model and load vector store
    embedding_model = OpenAIEmbeddings(model="text-embedding-ada-002")
    vectordb = Chroma(
        persist_directory="./chroma_db",
        collection_name="fitness_exercises",
        embedding_function=embedding_model
    )

    # create a retriever
    retriever = vectordb.as_retriever(search_kwargs={"k": 5})
    llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0.2)
    qa_chain = (
        {
            "context": retriever | RunnableLambda(format_docs),
            "question": RunnablePassthrough(),
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    print("Successfully created the QA chain.")
    return qa_chain

if __name__ == "__main__":
    qa_chain = create_qa_chain()
    if qa_chain:
        query = "Beginner-friendly leg workouts with no equipment"
        print(f"\nTesting the chain with a sample query: '{query}'")
        answer = qa_chain.invoke(query)
        print("\nSample Answer:")
        print(answer)
