"""
Compare measured CPU package energy (RAPL, logged by HWiNFO or LibreHardwareMonitor)
with the TDP-based estimate ECC used in the paper.

INPUTS (two CSV files, you create them while measuring):

1) power_log.csv   - the sensor log exported from HWiNFO / LibreHardwareMonitor
     required columns:  time, package_power_w
     time = timestamp (any format pandas can parse, same clock as your queries)
     package_power_w = "CPU Package Power" in watts (the RAPL package reading)

2) queries.csv     - one row per re-run query
     required columns:  query, start, end, ecc_j
     start / end = full timestamps (e.g. 2026-12-10 14:03:21.250) taken in Python
                   with datetime.now() right before and after the query
     ecc_j = the estimated CPU energy (ECC, J) of the same query from your framework

USAGE:   python rapl_validation.py power_log.csv queries.csv [idle_power_w]

idle_power_w (optional): average package power with the machine idle (measure for
about 60 s before the runs). If given, idle energy is subtracted, so the result is the
extra energy caused by the query, which is what ECC tries to estimate.
"""
import sys
import numpy as np
import pandas as pd
from scipy import stats


def energy_between(power, start, end):
    """Integrate package power (W) over [start, end] with the trapezoid rule -> joules."""
    seg = power[(power.index >= start) & (power.index <= end)]
    if len(seg) < 2:
        return np.nan
    t = (seg.index - seg.index[0]).total_seconds().to_numpy()
    y = seg.to_numpy()
    return float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(t)))


def main():
    power = pd.read_csv(sys.argv[1])
    queries = pd.read_csv(sys.argv[2])
    idle_w = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0

    power["time"] = pd.to_datetime(power["time"])
    power = power.set_index("time")["package_power_w"].sort_index()
    queries["start"] = pd.to_datetime(queries["start"])
    queries["end"] = pd.to_datetime(queries["end"])

    rows = []
    for _, q in queries.iterrows():
        dur = (q["end"] - q["start"]).total_seconds()
        e = energy_between(power, q["start"], q["end"])
        rapl = e - idle_w * dur if not np.isnan(e) else np.nan
        rows.append({"query": q["query"], "duration_s": dur,
                     "rapl_j": rapl, "ecc_j": q["ecc_j"],
                     "ratio_ecc_over_rapl": q["ecc_j"] / rapl if rapl and rapl > 0 else np.nan,
                     "n_power_samples": int(((power.index >= q["start"]) & (power.index <= q["end"])).sum())})
    out = pd.DataFrame(rows)
    print(out.round(2).to_string(index=False))

    ok = out.dropna(subset=["rapl_j", "ecc_j"])
    if len(ok) >= 4:
        pr = stats.pearsonr(ok["rapl_j"], ok["ecc_j"])
        sr = stats.spearmanr(ok["rapl_j"], ok["ecc_j"])
        print("\nn = %d queries" % len(ok))
        print("Pearson r  (RAPL, ECC) = %.2f  p = %.3g" % pr)
        print("Spearman rho (RAPL, ECC) = %.2f  p = %.3g" % sr)
        print("Median ECC / RAPL ratio = %.2f  (1.0 = estimate equals measurement)" % ok["ratio_ecc_over_rapl"].median())
        print("Mean absolute percentage error = %.0f%%" %
              (100 * ((ok["ecc_j"] - ok["rapl_j"]).abs() / ok["rapl_j"]).mean()))
    out.to_csv("rapl_validation_results.csv", index=False)
    print("\nSaved rapl_validation_results.csv")


if __name__ == "__main__":
    main()
