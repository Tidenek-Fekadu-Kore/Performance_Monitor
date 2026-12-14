
import pandas as pd

# Uncomment whichever DBMS(s) you want to run ---Paths to the three CSV files of each DBMS result at time
files = [
    """ r"path\parallel_execution\3D_relation_PosgreSQL_relational\3D_relation_Table7-8\3D_relation_Table7-8.csv",
    r"path\parallel_execution\3D_relation_PosgreSQL_relational\3D_relation_Table9-10\3D_relation_Table9-10.csv",
    r"path\parallel_execution\3D_relation_PosgreSQL_relational\3D_relation_Table11-13\3D_relation_Table11-13.csv" """
    
   """  r"path\parallel_execution\3D_relation_PosgreSQL_JSONB\3D_relation_Table7-8\3D_relation_Table7-8.csv",
    r"path\parallel_execution\3D_relation_PosgreSQL_JSONB\3D_relation_Table9-10\3D_relation_Table9-10.csv",
    r"path\parallel_execution\3D_relation_PosgreSQL_JSONB\3D_relation_Table11-13\3D_relation_Table11-13.csv" """

   """  r"path\parallel_execution\3D_relation_mongoDB_JSONB\3D_relation_Table7-8\3D_relation_Table7-8.csv", 
    r"path\parallel_execution\3D_relation_mongoDB_JSONB\3D_relation_Table9-10\3D_relation_Table9-10.csv",
    r"path\parallel_execution\3D_relation_mongoDB_JSONB\3D_relation_Table11-13\3D_relation_Table11-13.csv" """
]

results = []

for file in files:

    # Read CSV
    df = pd.read_csv(file)

    # Convert energy columns to numeric
    df["Energy_Consumed_CPU"] = pd.to_numeric(
        df["Energy_Consumed_CPU"], errors="coerce"
    )

    df["Energy_Consumed_Memory"] = pd.to_numeric(
        df["Energy_Consumed_Memory"], errors="coerce"
    )

    # Calculate total energy consumption
    df["ECC"] = (
        df["Energy_Consumed_CPU"] +
        df["Energy_Consumed_Memory"]
    )

    # Calculate metrics
    n_queries = df["Query"].count()

    mean_E_RAM = df["Energy_Consumed_Memory"].mean()

    mean_ECC = df["ECC"].mean()

    E_RAM_percentage = (
        mean_E_RAM / mean_ECC * 100
        if mean_ECC != 0 else 0
    )

    results.append({
        "Dataset": file.split("\\")[-1],
        "n (queries)": n_queries,
        "Mean E_RAM (J)": mean_E_RAM,
        "Mean ECC (J)": mean_ECC,
        "E_RAM / ECC (%)": E_RAM_percentage
    })


# Create summary table
summary = pd.DataFrame(results)

# Combine all three CSV files
all_data = pd.concat(
    [pd.read_csv(file) for file in files],
    ignore_index=True
)

# Convert energy columns to numeric
all_data["Energy_Consumed_CPU"] = pd.to_numeric(
    all_data["Energy_Consumed_CPU"], errors="coerce"
)

all_data["Energy_Consumed_Memory"] = pd.to_numeric(
    all_data["Energy_Consumed_Memory"], errors="coerce"
)

# Calculate total energy
all_data["ECC"] = (
    all_data["Energy_Consumed_CPU"] +
    all_data["Energy_Consumed_Memory"]
)

# Calculate overall metrics

overall_n = all_data["Query"].count()

overall_E_RAM = all_data["Energy_Consumed_Memory"].mean()

overall_ECC = all_data["ECC"].mean()

overall_percentage = (
    overall_E_RAM / overall_ECC * 100
    if overall_ECC != 0 else 0
)

# Add overall row
overall_row = pd.DataFrame([{
    "Dataset": "Overall",
    "n (queries)": overall_n,
    "Mean E_RAM (J)": overall_E_RAM,
    "Mean ECC (J)": overall_ECC,
    "E_RAM / ECC (%)": overall_percentage
}])

# Append overall row
final_summary = pd.concat(
    [summary, overall_row],
    ignore_index=True
)

# Display final table
print(final_summary.round(4).to_string(index=False))

# Save final table
final_summary.to_csv(
    r"path\parallel_execution\energy_summary.csv",
    index=False
)
