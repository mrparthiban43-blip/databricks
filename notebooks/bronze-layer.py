# Databricks notebook source
# DBTITLE 1,Load raw → store as Delta
df = spark.read.json("/mnt/raw/news/")

df.write.format("delta").mode("overwrite").saveAsTable("news_bronze")

# COMMAND ----------

# MAGIC %sql
# MAGIC select * from news_bronze
