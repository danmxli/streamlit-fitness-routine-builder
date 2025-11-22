import pandas as pd
import ast
# python scripts/data_preprocessing.py

# load dataset
df = pd.read_csv("./programs_detailed_boostcamp_kaggle.csv", low_memory=False)

# when filterning the dataframe, check if 'beginner' is in the level string
def is_beginner(level_str):
    if isinstance(level_str, str):
        return "'beginner'" in level_str.lower()
    return False
beginners = df[df['level'].apply(is_beginner)].copy()

if beginners.empty:
    print("No beginner exercises found with the new filtering logic.")
else:
    # extract relevant fields, handle missing values by checking alternative column names
    exercise_data = []
    for _, row in beginners.iterrows():
        name = row.get('exercise_name', '')
        desc = row.get('exercise_description', '') or row.get('description', '')
        target = row.get('target_muscles', '') or row.get('target', '') or row.get('body_part', '')
        equipment = row.get('equipment_needed', '') or row.get('equipment', '')
        
        exercise_data.append({
            'exercise_name': name,
            'description': desc,
            'target_muscles': target,
            'equipment': equipment
        })

    # save processed data to a new CSV file
    if exercise_data:
        processed_beginners_df = pd.DataFrame(exercise_data)
        processed_beginners_df.to_csv("beginner_exercises.csv", index=False)
        print(f"{len(processed_beginners_df)} beginner exercises have been processed and saved to beginner_exercises.csv")
    else:
        print("Found beginner programs, but could not extract exercise details.")

