# Databricks notebook source
# MAGIC %sql
# MAGIC
# MAGIC SELECT 'patients' AS source, COUNT(*) AS valid_records
# MAGIC FROM healthcare.default.silver_patients
# MAGIC UNION ALL
# MAGIC SELECT 'appointments', COUNT(*)
# MAGIC FROM healthcare.default.silver_appointments
# MAGIC UNION ALL
# MAGIC SELECT 'admissions', COUNT(*)
# MAGIC FROM healthcare.default.silver_admissions
# MAGIC UNION ALL
# MAGIC SELECT 'billing', COUNT(*)
# MAGIC FROM healthcare.default.silver_billing;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC SELECT 'patients' AS source, COUNT(*) AS rejected_records
# MAGIC FROM healthcare.default.silver_patients_rejected
# MAGIC UNION ALL
# MAGIC SELECT 'appointments', COUNT(*)
# MAGIC FROM healthcare.default.silver_appointments_rejected
# MAGIC UNION ALL
# MAGIC SELECT 'admissions', COUNT(*)
# MAGIC FROM healthcare.default.silver_admissions_rejected
# MAGIC UNION ALL
# MAGIC SELECT 'billing', COUNT(*)
# MAGIC FROM healthcare.default.silver_billing_rejected;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM healthcare.default.silver_billing_rejected;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     validation_reason,
# MAGIC     COUNT(*) AS rejected_records
# MAGIC FROM healthcare.default.silver_billing_rejected
# MAGIC GROUP BY validation_reason
# MAGIC ORDER BY rejected_records DESC;

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC SELECT
# MAGIC     'patients' AS source,
# MAGIC     (SELECT COUNT(*) FROM healthcare.default.bronze_patients) AS bronze_records,
# MAGIC     (SELECT COUNT(*) FROM healthcare.default.silver_patients) AS valid_records,
# MAGIC     (SELECT COUNT(*) FROM healthcare.default.silver_patients_rejected) AS rejected_records
# MAGIC
# MAGIC UNION ALL
# MAGIC
# MAGIC SELECT
# MAGIC     'appointments',
# MAGIC     (SELECT COUNT(*) FROM healthcare.default.bronze_appointments),
# MAGIC     (SELECT COUNT(*) FROM healthcare.default.silver_appointments),
# MAGIC     (SELECT COUNT(*) FROM healthcare.default.silver_appointments_rejected)
# MAGIC
# MAGIC UNION ALL
# MAGIC
# MAGIC SELECT
# MAGIC     'admissions',
# MAGIC     (SELECT COUNT(*) FROM healthcare.default.bronze_admissions),
# MAGIC     (SELECT COUNT(*) FROM healthcare.default.silver_admissions),
# MAGIC     (SELECT COUNT(*) FROM healthcare.default.silver_admissions_rejected)
# MAGIC
# MAGIC UNION ALL
# MAGIC
# MAGIC SELECT
# MAGIC     'billing',
# MAGIC     (SELECT COUNT(*) FROM healthcare.default.bronze_billing),
# MAGIC     (SELECT COUNT(*) FROM healthcare.default.silver_billing),
# MAGIC     (SELECT COUNT(*) FROM healthcare.default.silver_billing_rejected);
# MAGIC

# COMMAND ----------

