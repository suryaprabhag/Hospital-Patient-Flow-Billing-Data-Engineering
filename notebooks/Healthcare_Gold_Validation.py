# Databricks notebook source
# MAGIC %sql
# MAGIC SELECT * FROM healthcare.default.gold_appointment_performance;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM healthcare.default.gold_doctor_workload;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM healthcare.default.gold_bed_utilization;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT * FROM healthcare.default.gold_billing_summary;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     (SELECT COUNT(*)
# MAGIC      FROM healthcare.default.silver_appointments)
# MAGIC         AS silver_appointments,
# MAGIC
# MAGIC     (SELECT SUM(total_appointments)
# MAGIC      FROM healthcare.default.gold_appointment_performance)
# MAGIC         AS gold_appointments;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     SUM(total_amount) AS silver_billed_amount
# MAGIC FROM healthcare.default.silver_billing;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     SUM(total_billed_amount) AS gold_billed_amount
# MAGIC FROM healthcare.default.gold_billing_summary;

# COMMAND ----------

