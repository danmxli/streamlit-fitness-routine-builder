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
        st.info("Note: The underlying dataset is currently focused on beginner-level exercises.")

        with st.form("workout_form"):
            st.subheader("Tell me about your workout preferences:")

            # goal selection
            goal = st.selectbox(
                "What is your primary fitness goal?",
                ("Build Muscle", "Lose Fat", "Improve Mobility", "Increase Endurance", "General Fitness")
            )

            # time selection
            duration = st.slider(
                "How long do you have for your workout (in minutes)?",
                min_value=10, max_value=90, value=30, step=5
            )

            # equipment selection
            equipment_options = ["No Equipment", "Dumbbells", "Barbell", "Kettlebell", "Resistance Bands", "Full Gym"]
            equipment = st.multiselect(
                "What equipment do you have available?",
                equipment_options,
                default=["No Equipment"]
            )

            # additional user query
            custom_query = st.text_input("Any other requests? (e.g., 'focus on upper body', 'low-impact exercises')")

            submitted = st.form_submit_button("Build My Routine")

            if submitted:
                # construct a detailed query from the user's input
                full_query = (
                    f"I am a beginner looking for a {duration}-minute workout to {goal.lower()}. "
                    f"I have access to the following equipment: {', '.join(equipment)}. "
                )
                if custom_query:
                    full_query += f"Additionally, please consider the following: {custom_query}."
                else:
                    full_query += "Please provide a balanced workout routine."

                st.write(f"**Generated Query:** {full_query}")

                with st.spinner("Finding the best exercises for you..."):
                    try:
                        answer = qa_chain.invoke(full_query)
                        st.write(answer)
                    except Exception as e:
                        st.error(f"An error occurred while processing your query: {e}")
    else:
        st.error("Could not create the QA chain. Ensure your OPENAI_API_KEY is set as an environment variable and restart the app.")

if __name__ == "__main__":
    main()
