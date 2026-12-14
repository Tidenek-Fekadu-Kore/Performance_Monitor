import numpy as np
import pandas as pd
from scipy.stats import kruskal, linregress, pearsonr, spearmanr

# --- STEP 1: Uncomment whichever DBMS(s) you want to run ---Paths to the three CSV files of each DBMS result at time
dbms_files = {
   """  "PostgreSQL JSONB": [
        r"path\parallel_execution\3D_relation_PosgreSQL_JSONB\3D_relation_Table7-8\3D_relation_Table7-8.csv",
        r"path\parallel_execution\3D_relation_PosgreSQL_JSONB\3D_relation_Table9-10\3D_relation_Table9-10.csv",
        r"path\parallel_execution\3D_relation_PosgreSQL_JSONB\3D_relation_Table11-13\3D_relation_Table11-13.csv",
    ], """
    """  "PostgreSQL relational": [
         r"path\parallel_execution\3D_relation_PosgreSQL_relational\3D_relation_Table7-8\3D_relation_Table7-8.csv",
         r"path\parallel_execution\3D_relation_PosgreSQL_relational\3D_relation_Table9-10\3D_relation_Table9-10.csv",
         r"path\parallel_execution\3D_relation_PosgreSQL_relational\3D_relation_Table11-13\3D_relation_Table11-13.csv",
     ], """
    """  "MongoDB": [
        r"path\parallel_execution\3D_relation_mongoDB_JSONB\3D_relation_Table7-8\3D_relation_Table7-8.csv",
        r"path\parallel_execution\3D_relation_mongoDB_JSONB\3D_relation_Table9-10\3D_relation_Table9-10.csv",
         r"path\parallel_execution\3D_relation_mongoDB_JSONB\3D_relation_Table11-13\3D_relation_Table11-13.csv",
     ], """
}

# --- STEP 2: Exact column names ---
ET_COL = "Execution_Time"
ECC_COL = "Energy_Consumed_CPU"

summary_rows = []
ecc_groups = []
power_groups = []

for dbms_name, files in dbms_files.items():
  df = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)

  df[ET_COL] = pd.to_numeric(df[ET_COL], errors="coerce")
  df[ECC_COL] = pd.to_numeric(df[ECC_COL], errors="coerce")

  clean = df[[ET_COL, ECC_COL]].dropna()
  n = len(clean)
  et = clean[ET_COL]
  ecc = clean[ECC_COL]

  ecc_groups.append(ecc.values)
  power_groups.append((ecc / et).values)

  # Pearson r + 95% CI
  r, p_r = pearsonr(et, ecc)
  z = np.arctanh(r)
  se = 1.0 / np.sqrt(n - 3)
  ci_lo, ci_hi = np.tanh(z - 1.96 * se), np.tanh(z + 1.96 * se)

  # Spearman rho
  rho, p_rho = spearmanr(et, ecc)

  # OLS Linear Regression
  reg = linregress(et, ecc)

  summary_rows.append({
      "DBMS": dbms_name,
      "n": n,
      "Pearson r": f"{r:.2f}",
      "95% CI (r)": f"[{ci_lo:.2f}, {ci_hi:.2f}]",
      "Pearson p": "< 0.001" if p_r < 0.001 else f"{p_r:.3f}",
      "Spearman rho": f"{rho:.2f}",
      "Spearman p": "< 0.001" if p_rho < 0.001 else f"{p_rho:.3f}",
      "Slope (J/s)": f"{reg.slope:.2f}",
      "R^2": f"{reg.rvalue**2:.2f}",
  })

stats_df = pd.DataFrame(summary_rows)
print("=== Correlation & Regression Summary (ECC = CPU Energy) ===")
print(stats_df.to_string(index=False))

# Runs automatically only if 2 or more DBMSs are uncommented
if len(ecc_groups) >= 2:
  h_ecc, p_kw_ecc = kruskal(*ecc_groups)
  h_pow, p_kw_pow = kruskal(*power_groups)
  print(
      f"\nKruskal-Wallis (ECC across DBMS)     : H = {h_ecc:.2f}, p ="
      f" {p_kw_ecc:.2e}"
  )
  print(
      f"Kruskal-Wallis (ECC/ET across DBMS)  : H = {h_pow:.2f}, p ="
      f" {p_kw_pow:.2e}"
  )
