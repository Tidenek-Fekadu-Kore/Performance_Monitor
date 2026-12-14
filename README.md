# Cross-System Energy Profiling for Sustainable Data Management

Code, workloads and results for the paper **"Cross-System Energy Profiling for Sustainable Data Management: Comparing Relational and NoSQL Database Paradigms"**.

The framework monitors CPU utilization while database queries run, logs execution time, estimates CPU energy from utilization and processor TDP, and classifies queries by average estimated power (ECC/ET). It runs the same query families on three configurations of one IoT dataset:

- PostgreSQL JSONB
- PostgreSQL relational
- MongoDB

It extends our earlier PostgreSQL JSONB framework (Kore et al., IDEAS 2025). The estimation model, monitoring approach and ECC/ET thresholds are kept identical so the results remain comparable.

> **Important:** energy values are *estimates* from system-wide CPU utilization and TDP, not hardware measurements. A comparison with RAPL package power on 13 queries shows only moderate agreement (Spearman ρ = 0.59). Use the values for relative comparisons between queries and systems, not as absolute energy.

## What the code does

- Executes read-only queries (selection, distinct/group by, aggregation, arithmetic, casting, join) on each DBMS through platform adapters (`psycopg2` for PostgreSQL, `PyMongo` for MongoDB)
- Samples CPU and memory utilization every 0.1 s with `psutil` during each query
- Logs start/end time, execution time, utilization and estimated energy per query
- Computes:
  - ECC (CPU energy, J) = TDP × (CPU utilization / 100) × execution time
  - ECC/ET (average estimated power, W) and the Low (< 2 W) / Medium (2 to < 5 W) / High (≥ 5 W) categories
  - Pearson, Spearman and Kendall correlations between ET and ECC, with confidence intervals
- Produces the tables and figures used in the paper

## Repository structure

```
[adjust to your repository]
├── src/                 # monitoring, energy estimation, platform adapters
├── queries/             # workload files (81 PostgreSQL JSONB, 80 PostgreSQL relational, 79 MongoDB queries)
├── results/             # per-query result files (ET, CPU/memory utilization, ECC)
├── analysis/            # correlation, categorization, plotting scripts
├── validation_rapl/     # 13-query RAPL comparison (HWiNFO64 logs, scripts)
└── README.md
```

## Requirements

| Component | Version used |
|---|---|
| Python | 3.11.9 |
| psutil | 6.1.0 |
| matplotlib | 3.9.2 |
| numpy | 2.1.2 |
| psycopg2 | 2.9.10 |
| PyMongo | 4.15.4 |
| pandas, seaborn, scipy | [add versions] |
| PostgreSQL | 17.0 |
| MongoDB | 8.2.1 |

Experiments were run on a 13th Gen Intel Core i7-13700H (TDP 45 W, 14 cores / 20 threads), 16 GB RAM, Windows 11 Professional.

```bash
pip install -r requirements.txt
```

## Setup

1. **Data.** The experiments use a 2.5 GB subset of the CEBA platform (Environmental Cloud for the Benefit of Auvergne): `connecsens.json_montoldre_row` (2,235,825 rows) and `connecsens.json_file` (7,474 rows). 
The dataset used in this research was obtained from the CEBA platform (https://ceba.uca.fr/login). The original dataset is not included in this repository. Access to the dataset may be requested directly through CEBA and is subject to approval by the relevant data owners.

2. **Three configurations from the same source data.**
   - PostgreSQL JSONB: two tables, relational columns plus a JSONB payload column
   - PostgreSQL relational: one flattened table with typed columns
   - MongoDB: one collection of denormalized documents
   [Add the schema/import scripts.]
3. **Indexes.** Left as on the platform: PostgreSQL primary keys plus the index on `server-timestampUTC`; MongoDB default `_id` only.
4. **Configuration.** Set connection strings, the processor TDP (45 W for the i7-13700H) and the sampling interval (0.1 s) in `[config file]`. To run on other hardware, change the TDP value.

## Running the experiments

```bash
# [replace with your actual commands]
python src/run_benchmark.py --dbms postgres_jsonb --queries queries/postgres_jsonb.sql
python src/run_benchmark.py --dbms postgres_relational --queries queries/postgres_relational.sql
python src/run_benchmark.py --dbms mongodb --queries queries/mongodb.py
```

### Cold-start protocol

Each query was run once from a cold state. Programmatic cache clearing (`DISCARD ALL`, plan-cache clearing) does not clear the engine buffer cache or the OS filesystem cache, so between runs we:

1. stop the database service,
2. flush the operating system's filesystem buffers,
3. restart the service.

These steps are performed outside the monitored interval. The identical procedure is applied to all three configurations. [Add the script or exact steps you used on Windows.]

## Outputs

- `results/*.csv`: one row per query (query text, ET, average CPU and memory utilization, ECC, ECC/ET, power category, TAR, output rows)
- `analysis/`: scripts that reproduce the paper's tables (median ECC and ECC/ET per family, category counts, correlations) and figures

## Reproducing the paper

| Paper item | Script / file |
|---|---|
| Table 4 (before/after query reformulation) | `[path]` |
| Table 5 (median ECC and ECC/ET per family) | `[path]` |
| Table 6 (power categories) | `[path]` |
| Table 7 (correlations) | `[path]` |
| Tables 9-10 (RAPL validation) | `[path]` |
| Figures | `[path]` |

## Limitations

- Energy is estimated from system-wide CPU utilization × TDP; it does not capture frequency scaling, idle power or non-CPU components
- Each query was run once; run-to-run variability was not measured
- The three configurations were run in different sessions, so background load may differ
- Read-only workloads, one dataset, one machine, cold-start (I/O-bound) conditions only
- Each system uses its natural schema and indexes, so differences reflect engine, data model and index design together

See Section 4.9 of the paper for details.

## Citation

If you use this code or data, please cite:

```bibtex
@article{kore2026crosssystem,
 (Under review — will attach once published)
}
```

and the earlier framework:

> Kore, T. F., Sarramia, D., Kang, M.-A., Pinet, F. *Towards sustainable DBMS: A framework for real-time energy estimation and query categorization.* Proc. IDEAS 2025, pp. 171-183. https://doi.org/10.1007/978-3-032-06744-9_13

## Funding

Financed by the French government IDEX-ISITE initiative 16-IDEX-0001 (CAP 20-25).

## Contact

[Tidenek Fekadu Kore, tidenek.kore@gmail.com]
