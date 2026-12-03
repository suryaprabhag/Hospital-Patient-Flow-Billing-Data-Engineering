# Hospital Patient Flow & Billing Analytics

### End-to-End Healthcare Data Engineering | Databricks · PySpark · Delta Lake · Lakeflow Spark Declarative Pipelines

An end-to-end **healthcare analytics data engineering project** that turns four synthetic hospital CSV datasets into reliable, business-ready analytics using the **Medallion Architecture (Bronze → Silver → Gold)**. The solution covers ingestion, standardization, data-quality checks, rejected-record handling, reconciliation, and reporting with a Databricks AI/BI dashboard.

![Hospital Analytics Dashboard](screenshots/HealthcareDashboard.png)

## Business problem

A multi-branch hospital group operating in **Pune, Mumbai, and Bengaluru** has appointments, patient registration, admissions, and billing data spread across separate files. Without a unified data model, it is harder to answer questions such as:

- Which branches and departments have the longest patient waiting times or highest appointment no-show rates?
- How many admissions occur, which wards use the most beds, and how long do patients stay?
- How much was billed, how much was covered by insurance or paid by patients, and what remains outstanding?
- Which records are invalid or duplicated, and why were they rejected?

## Technology stack

| Component | Technology |
| --- | --- |
| Platform | Databricks |
| Processing | PySpark / Spark SQL |
| Storage | Delta Lake |
| Governance and source storage | Unity Catalog, Volumes |
| File ingestion | Auto Loader (`cloudFiles`) |
| Pipeline | Lakeflow Spark Declarative Pipelines (SDP) |
| Architecture | Bronze, Silver, Gold |
| Reporting | Databricks AI/BI Dashboard |
| Data validation | PySpark rules, SQL checks, reconciliation notebooks |

## Architecture

```text
Synthetic CSV files (4)
        |
        v
Unity Catalog Volume
/Volumes/healthcare/healthcare_schema/landing/
        |
        v
Bronze: streaming tables (Auto Loader)
  - bronze_patients
  - bronze_appointments
  - bronze_admissions
  - bronze_billing
        |
        v
Silver: standardized + validated records
  - validated views (all records with validation status)
  - accepted views (valid records)
  - rejected views (reason codes and timestamps)
        |
        v
Gold: analytics materialized views
  - gold_appointment_performance
  - gold_doctor_workload
  - gold_bed_utilization
  - gold_billing_summary
        |
        v
Databricks AI/BI Dashboard
```

### Lakeflow pipeline dependency graph

![Lakeflow SDP DAG](screenshots/HealthcarePipelineGraph.png)

## Source datasets

All input data is **synthetic** and covers the January–June 2026 project scenario.

| Source | Records in reference dataset | Columns | Purpose |
| --- | ---: | ---: | --- |
| `patients.csv` | 606 | 7 | Patient master information |
| `appointments.csv` | 3,008 | 13 | Outpatient visits and consultation times |
| `admissions.csv` | 704 | 10 | Inpatient admissions and bed utilization |
| `billing.csv` | 2,800 | 12 | Consultation/admission bills and payments |

## Medallion implementation

### Bronze — Raw ingestion

**File:** [`pipeline/transformations/bronze_healthcare_sdp.py`](pipeline/transformations/bronze_healthcare_sdp.py)

- Uses Spark Auto Loader to read CSV files from the landing Volume.
- Preserves source column values as strings, without cleansing them.
- Adds `ingestion_timestamp` and `source_file_name` for traceability.
- Creates four Delta streaming tables.

### Silver — Cleaning, validation, and rejected records

**File:** [`pipeline/transformations/silver_healthcare_sdp.py`](pipeline/transformations/silver_healthcare_sdp.py)

- Trims and standardizes text values and status fields.
- Safely parses dates, timestamps, and billing amounts.
- Checks mandatory identifiers, valid categories, chronological consistency, duplicate business keys, and billing rules.
- Records all failed validation reasons and separates valid and rejected records.
- Produces three datasets for each of the four sources: **validated**, **valid**, and **rejected** (12 Silver datasets total).

Examples of data-quality rules:

| Dataset | Example validations |
| --- | --- |
| Patients | Patient ID/name required; valid date of birth, gender, registration date; no duplicate patient IDs |
| Appointments | Required patient/branch/doctor fields; valid appointment status and consultation time ordering; no duplicate appointment IDs |
| Admissions | Required bed and branch; valid ward and admission status; discharge after admission; no duplicate admission IDs |
| Billing | Valid bill reference and type; non-negative amounts; amounts cannot exceed total; payment status must agree with amounts; no duplicate bill IDs |

### Gold — Hospital analytics

**File:** [`pipeline/transformations/gold_healthcare_sdp.py`](pipeline/transformations/gold_healthcare_sdp.py)

| Gold table | Analytics delivered |
| --- | --- |
| `gold_appointment_performance` | Appointment counts, no-shows, wait time, appointment delays by date/branch/department |
| `gold_doctor_workload` | Doctor-level appointments, completed consultations, unique patients, consultation duration |
| `gold_bed_utilization` | Admissions, distinct beds used, discharge counts, length of stay by ward and branch |
| `gold_billing_summary` | Total billed, insurance-covered, patient-paid, outstanding balance and collection rate |

> **Metric note:** `distinct_beds_used` is not a bed occupancy rate. Occupancy percentage cannot be calculated without bed capacity data.

## Data quality and reconciliation

The project verifies that each source's original records are accounted for:

```text
Bronze count = Silver valid count + Silver rejected count
```

**Expected counts from the supplied reference dataset:**

| Dataset | Bronze | Silver valid | Silver rejected |
| --- | ---: | ---: | ---: |
| Patients | 606 | 580 | 26 |
| Appointments | 3,008 | 2,958 | 50 |
| Admissions | 704 | 676 | 28 |
| Billing | 2,800 | 2,757 | 43 |
| **Total** | **7,118** | **6,971** | **147** |

These are **reference expectations documented for the supplied dataset**; they should be verified against the actual notebook outputs in your environment.

Validation code is in [`notebooks/`](notebooks/):

- [`Healthcare_Source_Data_Profiling.py`](notebooks/Healthcare_Source_Data_Profiling.py) — file structure, row counts, schema and missing values.
- [`Healthcare_Bronze_Validation.py`](notebooks/Healthcare_Bronze_Validation.py) — ingestion counts and metadata checks.
- [`Healthcare_Silver_Validation.py`](notebooks/Healthcare_Silver_Validation.py) — accepted/rejected records, reason codes and reconciliation.
- [`Healthcare_Gold_Validation.py`](notebooks/Healthcare_Gold_Validation.py) — metric and aggregation reconciliation.

## Analytics dashboard

The dashboard design follows three reporting pages:

| Page | Focus |
| --- | --- |
| **Appointment Experience** | Appointments, completion, no-show rates, waiting times and department comparisons |
| **Doctors & Bed Use** | Doctor workload, consultation duration, admissions and length of stay |
| **Billing & Collections** | Billed amount, insurance coverage, patient payments, outstanding amount and collection rates |

See the [dashboard screenshot](screenshots/HealthcareDashboard.png).

### Project reference benchmarks

The project documentation provides these benchmark metrics for validating a dashboard built on the supplied dataset:

| KPI | Expected reference value |
| --- | ---: |
| Valid appointments | 2,958 |
| Completed appointments | 2,347 |
| No-show rate | 10.31% |
| Average wait before consultation | 18.45 minutes |
| Valid admissions | 676 |
| Average length of stay | 84.9 hours |
| Total billed | ₹42,389,839.91 |
| Outstanding amount | ₹4,512,295.31 |
| Collection rate | 89.36% |

These benchmarks are not hardcoded in the pipeline; computed results should be checked against the Gold table queries.

## Repository structure

```text
Hospital-Patient-Flow-Billing-Data-Engineering/
├── data/
│   ├── admissions.csv
│   ├── appointments.csv
│   ├── billing.csv
│   └── patients.csv
├── docs/
│   └── Hospital_Analytics_Project_Documentation.docx.pdf
├── notebooks/
│   ├── Healthcare_Bronze_Validation.py
│   ├── Healthcare_Gold_Validation.py
│   ├── Healthcare_Silver_Validation.py
│   └── Healthcare_Source_Data_Profiling.py
├── pipeline/
│   └── transformations/
│       ├── bronze_healthcare_sdp.py
│       ├── gold_healthcare_sdp.py
│       └── silver_healthcare_sdp.py
├── screenshots/
│   ├── HealthcareDashboard.png
│   └── HealthcarePipelineGraph.png
└── README.md
```

## How to run in Databricks

1. Create or select the Unity Catalog catalog `healthcare` and target schema `default`.
2. Create source schema `healthcare_schema` and Volume `landing` under catalog `healthcare`.
3. Upload all four CSV files from `data/` to:

   ```text
   /Volumes/healthcare/healthcare_schema/landing/
   ```

4. In **Jobs & Pipelines**, create an **ETL pipeline** (Lakeflow SDP) targeting catalog `healthcare` and schema `default`.
5. Add all three Python files in `pipeline/transformations/` as pipeline source files.
6. Run the pipeline to create the Bronze, Silver and Gold datasets.
7. Run the profiling and validation notebooks in `notebooks/` using Databricks compute.
8. Build or connect the AI/BI dashboard using the four Gold tables in `healthcare.default`.

**Important:** The Auto Loader code is configured for the supplied CSV filenames. If you plan to ingest recurring files with new names, review `pathGlobFilter`, file-arrival triggering and append/overwrite behavior before treating the pipeline as automated incremental ingestion.

## Project documentation

Detailed requirements, expected metrics, validation rules, architecture and implementation reference are available in:

[Hospital Analytics Project Documentation (PDF)](docs/Hospital_Analytics_Project_Documentation.docx.pdf)

## Future enhancements

- Configure and test a Databricks Workflow to run the SDP pipeline on a schedule or supported file-arrival trigger.
- Add an automated post-run validation task and alerting.
- Add more data-quality monitoring and historical trend comparisons.
- Add bed-capacity source data to support true occupancy-rate analysis.

---

**Project focus:** Reliable hospital analytics through automated data ingestion, validated transformation layers, and actionable reporting.
