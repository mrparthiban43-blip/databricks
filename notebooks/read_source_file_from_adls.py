# Databricks notebook source
# DBTITLE 1,access_azure_blob
import json

# Path to your JSON file in Databricks workspace
config_path = "/Workspace/parthi_dev/access/access_key.json"

# Read the JSON file
with open(config_path, "r") as f:
    config = json.load(f)

# Extract values
storage_account_name = config["storage_account_name"]
access_key = config["access_key"]

# Set Spark config for Blob Storage access (using blob endpoint instead of dfs)
spark.conf.set(
    f"fs.azure.account.key.{storage_account_name}.blob.core.windows.net",
    access_key
)

# Define container and file
container_name = "raw-financial-data"
file_name = "global_ai_jobs.csv"

# Read CSV file from Azure Blob Storage (using wasbs:// protocol)
df = spark.read.option("header", "true").option("inferSchema", "true") \
    .csv(f"wasbs://{container_name}@{storage_account_name}.blob.core.windows.net/{file_name}")

# Preview data
#df.show(5)
#df.printSchema()

# COMMAND ----------

# DBTITLE 1,Cell 2
df.createOrReplaceTempView("df")

spark.sql("""
Create or replace table parthi_dev_sql.bronze_global_ai_data
using delta 
as 
select *, current_timestamp() as load_ts
from df
""")

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from parthi_dev_sql.bronze_global_ai_data limit 10;

# COMMAND ----------

# DBTITLE 1,select command using pyspark
selection=df.select("country").distinct()
selection.display()

# COMMAND ----------

# DBTITLE 1,Using where clause in PySpark
where_selection=df.where("country == India")
where_selection.display()
