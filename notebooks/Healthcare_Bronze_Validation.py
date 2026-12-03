# Databricks notebook source
# MAGIC %sql
# MAGIC -- Validate Bronze table row counts
# MAGIC
# MAGIC SELECT 'bronze_patients' AS table_name, COUNT(*) AS total_rows
# MAGIC FROM healthcare.default.bronze_patients
# MAGIC
# MAGIC UNION ALL
# MAGIC
# MAGIC SELECT 'bronze_appointments', COUNT(*)
# MAGIC FROM healthcare.default.bronze_appointments
# MAGIC
# MAGIC UNION ALL
# MAGIC
# MAGIC SELECT 'bronze_admissions', COUNT(*)
# MAGIC FROM healthcare.default.bronze_admissions
# MAGIC
# MAGIC UNION ALL
# MAGIC
# MAGIC SELECT 'bronze_billing', COUNT(*)
# MAGIC FROM healthcare.default.bronze_billing;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     source_file_name,
# MAGIC     ingestion_timestamp,
# MAGIC     COUNT(*) AS total_records
# MAGIC FROM healthcare.default.bronze_appointments
# MAGIC GROUP BY
# MAGIC     source_file_name,
# MAGIC     ingestion_timestamp;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC DESCRIBE TABLE healthcare.default.bronze_patients;

# COMMAND ----------

