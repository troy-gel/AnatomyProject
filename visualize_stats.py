import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# 1. Load the data 
df = pd.read_excel('BreastStudyMasterData_Fixed.xlsx', header=1)
sns.set_theme(style="whitegrid")
# 2. Pick the columns you want to visualize
measurements = [

   'Nipple to Shoulder',
   'Nipple to Collarbone', 
    'Around Chest at 45 Degrees', 
    'Armpit to Armpit',
    'Cup Edge to Chest Wall'
]
# 3. Loop through and create a statistical plot for each one
for col in measurements:
    print(f"Generating stats visualization for: {col}...")
    
    # Clean the data and drop any blank cells
    clean_data = pd.to_numeric(df[col], errors='coerce').dropna()
    
    # Calculate our statistics (Mode has been removed!)
    col_mean = clean_data.mean()
    col_median = clean_data.median()
    col_std = clean_data.std()
    
    # Calculate the Range
    col_min = clean_data.min()
    col_max = clean_data.max()
    col_range = col_max - col_min
    
    # Set up the graph size
    plt.figure(figsize=(10, 6))
    
    # Plot the base Histogram
    sns.histplot(clean_data, kde=True, color="black", bins=15)
    
    # --- ADD THE STATISTICAL OVERLAYS ---
    
    # Draw vertical lines for Mean and Median
    plt.axvline(col_mean, color='red', linestyle='--', linewidth=2.5, label=f'Mean: {col_mean:.1f}')
    plt.axvline(col_median, color='green', linestyle='-', linewidth=2.5, label=f'Median: {col_median:.1f}')
    
    # Draw a shaded box for the Standard Deviation
    plt.axvspan(col_mean - col_std, col_mean + col_std, color='red', alpha=0.1, label=f'±1 Std Dev ({col_std:.1f})')
    
    # --- UPDATE: Add the Range to the Legend with a Black Line ---
    # We pass empty brackets for data, but specify color='black' and a solid linestyle!
    plt.plot([], [], color='black', linestyle='-', linewidth=2.5, label=f'Range: {col_range:.1f} ({col_min:.1f} to {col_max:.1f})')
    
    # Add titles and labels
    #plt.title(f'Distribution of {col}', fontsize=14, fontweight='bold')
    plt.xlabel(f'{col} Measurement (cm)', fontsize=14, fontweight='bold')
    plt.ylabel('Number of Participants')
    
    # Put a legend in the top corner 
    plt.legend()
    
    # Clean up the layout and display the graphs
    plt.tight_layout()
    plt.show()
print("All statistical visualizations finished!")