import sys, glob, pandas as pd
folder, out = sys.argv[1], sys.argv[2]
d = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(folder + "/*.csv"))], ignore_index=True)
q = pd.DataFrame({
    "query": d["Query"].astype(str).str.replace(r"\s+", " ", regex=True).str[:40],
    "start": d["Query_Start_Time"],
    "end":   d["Query_End_Time"],
    "ecc_j": d["Energy_Consumed_CPU"],
})
q.to_csv(out, index=False)
print(q)