#import pandas as pd
#df = pd.read_csv("power_jsonb.csv", encoding="latin1")
#df["time"] = pd.to_datetime(df["Date"] + " " + df["Time"], dayfirst=True, errors="coerce")
#out = df[["time", "CPU Package Power [W]"]].dropna()
#out.columns = ["time", "package_power_w"]
#out.to_csv("power_jsonb_clean.csv", index=False)
#print(out.head(), out.tail())
#idle = out[(out["time"] >= "2026-12-06 22:14:47.131851") & (out["time"] <= "2026-12-06 22:23:20")]["package_power_w"].mean()
#print("IDLE POWER (W):", idle)
import pandas as pd

# Step 4: Convert the HWiNFO log
df = pd.read_csv("rapl_relational.csv", encoding="latin1")
df["time"] = pd.to_datetime(df["Date"] + " " + df["Time"], dayfirst=True, errors="coerce")
out = df[["time", "CPU Package Power [W]"]].dropna()
out.columns = ["time", "package_power_w"]
out.to_csv("power_rel_clean.csv", index=False)
print(out.head(), "\n", out.tail())

# Step 5: Compute the idle power
idle = out[(out["time"] >= "2026-12-06 23:46:15") & (out["time"] <= "2026-12-06 23:48:15")]["package_power_w"].mean()
print("REL_IDLE:", idle)

python -c "import pandas as pd; df=pd.read_csv('rapl_mongodb.csv', encoding='latin1'); df['time']=pd.to_datetime(df['Date']+' '+df['Time'], dayfirst=True, errors='coerce'); out=df[['time','CPU Package Power [W]']].dropna(); out.columns=['time','package_power_w']; out.to_csv('power_mongo_clean.csv', index=False); print('MONGO_IDLE:', out[(out['time']>='2026-12-07 00:52:20')&(out['time']<='2026-12-07 00:53:05')]['package_power_w'].mean())"

