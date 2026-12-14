from pathlib import Path
import pandas as pd

def process_hwinfo_log(in_file: Path, out_file: Path, idle_start: str, idle_end: str, label: str):
    out = (
        pd.read_csv(in_file, encoding="latin1")
        .assign(time=lambda d: pd.to_datetime(d["Date"] + " " + d["Time"], dayfirst=True, errors="coerce"))
        [["time", "CPU Package Power [W]"]]
        .dropna()
        .rename(columns={"CPU Package Power [W]": "package_power_w"})
    )
    
    out.to_csv(out_file, index=False)
    print(out.head(), "\n", out.tail())
    
    idle = out.loc[out["time"].between(idle_start, idle_end), "package_power_w"].mean()
    print(f"{label}_IDLE:", idle)
    return idle

# Define the shared base folder once
BASE_DIR = Path(r"path\parallel_execution\source_JSON_SQL\rapl_validation")

# Run 1: JSONB (uncomment when needed)
# jsonb_idle = process_hwinfo_log(
#     in_file=BASE_DIR / r"runs_jsonb\result_jsonb\power_jsonb.csv",
#     out_file=BASE_DIR / r"runs_jsonb\result_jsonb\power_jsonb_clean.csv",
#     idle_start="2026-12-06 22:14:47.131851",
#     idle_end="2026-12-06 22:23:20",
#     label="JSON"
# )

# Run 2: Relational
rel_idle = process_hwinfo_log(
    in_file=BASE_DIR / r"runs_relational\relational_result\rapl_relational.csv",
    out_file=BASE_DIR / r"runs_relational\relational_result\power_rel_clean.csv",
    idle_start="2026-12-06 23:46:15",
    idle_end="2026-12-06 23:48:15",
    label="REL"
)
