import streamlit as st
from scripts.retriever_chain import create_qa_chain

def main():
    """
    Main function to run the Streamlit chatbot application.
    """
    st.set_page_config(page_title="Fitness Routine Builder")
    st.title("Fitness Routine Builder Chatbot")
    
    qa_chain = create_qa_chain()

    if qa_chain:
        st.success("QA chain created successfully.")
        query = st.text_input("Ask a fitness question:")

        if query:
            with st.spinner("Finding the best exercises for you..."):
                try:
                    answer = qa_chain.invoke(query)
                    st.write(answer)
                except Exception as e:
                    st.error(f"An error occurred while processing your query: {e}")
    else:
        st.error("Could not create the QA chain. Ensure your OPENAI_API_KEY is set as an environment variable and restart the app.")

if __name__ == "__main__":
    main()
