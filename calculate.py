import pandas as pd

# 1. Load the data
df = pd.read_excel('BreastStudyMasterData_Fixed.xlsx', header=1)

print("Data loaded! Starting calculations...")

# 2. Define your logic for the Cup Sizes using a dictionary
cup_to_inches = {
    'A': 1,
    'B': 2,
    'C': 3,
    'D': 4,
    'DD': 5
}

# 3. Translate letters to inches
cup_inches = df['Cup Size'].str.strip().map(cup_to_inches)

# --- THE FIX IS HERE ---
# Force Python to treat 'Band Size' as actual numbers.
# errors='coerce' means if it finds a completely broken entry (like a word), it safely turns it blank instead of crashing!
df['Band Size'] = pd.to_numeric(df['Band Size'], errors='coerce')
# -----------------------

# 4. Convert both measurements to centimeters (1 inch = 2.54 cm)
band_cm = df['Band Size'] * 2.54
cup_cm = cup_inches * 2.54

# 5. Add them together for the final sum
calculated_chest_cm = band_cm + cup_cm

# 6. Insert the new column right next to "Around Chest"
chest_index = df.columns.get_loc('Around Chest')
df.insert(chest_index + 1, 'Calculated Chest (cm)', calculated_chest_cm)

# 7. Save everything to a brand new Excel file
df.to_excel('Calculated_Anatomy_Data.xlsx', index=False)

print("Success! Open your folder to see the new 'Calculated_Anatomy_Data.xlsx' file.")