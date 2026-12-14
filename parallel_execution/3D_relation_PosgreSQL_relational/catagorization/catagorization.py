import pandas as pd

# Load your CSV file
file_path ='path/parallel_execution/3D_relation_PosgreSQL_relational/3D_relation_Table7-8/updated_query_data.csv'  # Update with your file path
#file_path ='path/parallel_execution/3D_relation_PosgreSQL_relational/3D_relation_Table9-10/updated_query_data.csv'  
#file_path ='path/parallel_execution/3D_relation_PosgreSQL_relational/3D_relation_Table11-13/updated_query_data.csv' 

df = pd.read_csv(file_path)
# Strip any whitespace from column names
df.columns = df.columns.str.strip()

# Define categorization function
def categorize(Power_Consumption):
    if Power_Consumption < 2:
        return 'Low'
    elif 2 <= Power_Consumption < 5:
        return 'Medium'
    else:
        return 'High'

# Apply the function to create a new column
df['Energy_Consumption_Group'] = df['Power_Consumption'].apply(categorize)

# Save the updated DataFrame to a new CSV file
updated_file_path = 'path/parallel_execution/3D_relation_PosgreSQL_relational/3D_relation_Table7-8/catagorization.csv'  # Update with your desired file path
#updated_file_path = 'path/parallel_execution/3D_relation_PosgreSQL_relational/3D_relation_Table9-10/catagorization.csv' 
#updated_file_path = 'path/parallel_execution/3D_relation_PosgreSQL_relational/3D_relation_Table11-13/catagorization.csv'  

df.to_csv(updated_file_path, index=False)

print(f"Updated CSV saved at: {updated_file_path}")
