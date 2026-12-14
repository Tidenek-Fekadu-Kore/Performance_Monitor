from pathlib import Path
import pandas as pd

def extract_query_windows(in_folder: Path, out_file: Path, exclude_names: list[str] = None):
    exclude = set(exclude_names or [])
    
    # Grab all .csv files directly inside in_folder, skipping power logs or output files
    csv_files = sorted(
        f for f in in_folder.glob("*.csv")
        if f.name not in exclude and f != out_file
    )
    
    d = pd.concat([pd.read_csv(f) for f in csv_files], ignore_index=True)
    
    q = pd.DataFrame({
        "query": d["Query"].astype(str).str.replace(r"\s+", " ", regex=True).str[:40],
        "start": d["Query_Start_Time"],
        "end":   d["Query_End_Time"],
        "ecc_j": d["Energy_Consumed_CPU"],
    })
    
    out_file.parent.mkdir(parents=True, exist_ok=True)
    q.to_csv(out_file, index=False)
    print(f"--- Saved: {out_file} ---")
    print(q, "\n")
    return q

# Define your shared base folder 
BASE_DIR = Path(r"path\parallel_execution\source_JSON_SQL\rapl_validation")

# 1. JSONB Queries
q_jsonb = extract_query_windows(
    in_folder=BASE_DIR / "runs_jsonb",
    out_file=BASE_DIR / r"runs_jsonb\result_jsonb\queries_jsonb.csv",
    exclude_names=["power_jsonb.csv", "power_jsonb_clean.csv"]
)

# 2. Relational Queries
q_rel = extract_query_windows(
    in_folder=BASE_DIR / "runs_relational",
    out_file=BASE_DIR / r"runs_relational\relational_result\queries_relational.csv",
    exclude_names=["rapl_relational.csv", "power_rel_clean.csv"]
)
