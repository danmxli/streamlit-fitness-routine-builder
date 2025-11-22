# Fitness Routine Builder Agent
This LangChain agent targets professionals (ages 25-45) new to fitness. It generates personalized workout routines based on user preferences, fitness levels, and goals.

### Local Setup Instructions
1. **Clone the repository and setup the environment**:
   ```bash
   git clone https://github.com/danmxli/streamlit-fitness-routine-builder
   cd streamlit-fitness-routine-builder

   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements-dev.txt

   export OPENAI_API_KEY='your_openai_api_key_here'
   touch .kaggle/kaggle.json
   echo '{"username":"your_kaggle_username","key":"your_kaggle_key_here"}' > .kaggle/kaggle.json
   chmod 600 .kaggle/kaggle.json
   ```

2. **Download the dataset and run the preprocessing script**:
   ```bash
   kaggle datasets download -d adnanelouardi/600k-fitness-exercise-and-workout-program-dataset
   unzip -o 600k-fitness-exercise-and-workout-program-dataset.zip

   python scripts/data_preprocessing.py
   ```

3. **Run the script to construct descriptive text for each exercise**:
   ```bash
   python scripts/construct_text.py
   ```

4. **Run the script to create and store embeddings**:
   ```bash
   python scripts/embed_exercises.py

   # Optional: Run the script to test the RetrievalQA chain
   python scripts/retriever_chain.py
   ```

5. **Start the Streamlit app**:
   ```bash
   streamlit run app.py
   ```