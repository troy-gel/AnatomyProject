import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the data using the second row for headers
df = pd.read_excel('BreastStudyMasterData_Fixed.xlsx', header=1)
sns.set_theme(style="whitegrid")

# --- VARIABLES TO CHANGE ---
# Let's use 'Cup Size Used' for the X-axis for now.
# (You could also try 'A-P Fit', 'L-R Fit', etc. from your printout!)
fit_column = 'Cup Size Used' 

# Notice these perfectly match the Capitalization from your printout!
measurements = [
    'Around Chest 45', 
    'Nipple to Shoulder', 
    'Nipple to Collarbone'
]

# 2. The Loop
for col in measurements:
    print(f"Generating graphs for: {col}...")
    
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))
    
    # --- PLOT 1: The Box Plot ---
    # We added hue=fit_column and legend=False to silence the warning!
    sns.boxplot(
        data=df, x=fit_column, y=col, ax=axes[0], 
        palette="Set2", hue=fit_column, legend=False
    )
    axes[0].set_title(f"Box Plot: {col} by Fit")
    axes[0].set_ylabel(f"{col} Measurement (cm)")
    axes[0].set_xlabel(fit_column)
    
    # --- PLOT 2: The Violin Plot ---
    sns.violinplot(
        data=df, x=fit_column, y=col, ax=axes[1], 
        palette="Set2", inner="quartile", hue=fit_column, legend=False
    )
    axes[1].set_title(f"Violin Plot: {col} by Fit")
    axes[1].set_ylabel(f"{col} Measurement (cm)")
    axes[1].set_xlabel(fit_column)
    
    # 3. Clean up the layout and display the graphs
    plt.tight_layout() # Typo fixed here!
    
    # Pauses here until you close the graph window, then loops to the next!
    plt.show() 

print("All graphs finished!")