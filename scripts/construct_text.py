import pandas as pd
import json

def construct_exercise_texts():
    """
    Reads the beginner_exercises.csv file, constructs a descriptive text for each exercise,
    and saves the texts to a JSON file.
    """
    try:
        df = pd.read_csv("beginner_exercises.csv")
    except FileNotFoundError:
        print("Error: beginner_exercises.csv not found. Run the data preprocessing step first.")
        return

    exercise_texts = []
    for _, row in df.iterrows():
        # ensure row values are strings before using .get() or other string methods
        name = str(row.get('exercise_name', ''))
        desc = str(row.get('description', ''))
        target = str(row.get('target_muscles', ''))
        equipment = str(row.get('equipment', ''))

        text_parts = []
        if name and name.lower() != 'nan':
            text_parts.append(f"Exercise: {name}")
        if desc and desc.lower() != 'nan':
            # avoid generic descriptions
            if "this program is designed to help athletes succeed" not in desc.lower():
                 text_parts.append(f"Description: {desc}")
        if target and target.lower() != 'nan':
            text_parts.append(f"Target muscles: {target}")
        if equipment and equipment.lower() != 'nan':
            text_parts.append(f"Equipment: {equipment}")
        
        if len(text_parts) > 1:  # only add if there's more than just the name
            exercise_texts.append(" \n".join(text_parts))

    if exercise_texts:
        with open('exercise_texts.json', 'w') as f:
            json.dump(exercise_texts, f, indent=2)
        print(f"Successfully constructed and saved {len(exercise_texts)} exercise texts to exercise_texts.json.")
    else:
        print("No exercise texts were constructed. Check the input file.")

if __name__ == "__main__":
    construct_exercise_texts()
