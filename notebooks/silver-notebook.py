# Databricks notebook source
# DBTITLE 1,Schema enforcement
from pyspark.sql.functions import col

df = spark.table("news_bronze")

silver_df = df.select(
    col("title"),
    col("description"),
    col("content"),
    col("source.name").alias("source"),
    col("publishedAt").alias("published_at"),
    col("url")
)

# COMMAND ----------

# DBTITLE 1,Handle late arrival
from pyspark.sql.functions import to_timestamp

silver_df = silver_df.withColumn(
    "published_at",
    to_timestamp("published_at")
)

# COMMAND ----------

# DBTITLE 1,Add full_text
from pyspark.sql.functions import concat_ws

silver_df = silver_df.withColumn(
    "full_text",
    concat_ws(" ", "title", "description", "content")
)

# COMMAND ----------

# DBTITLE 1,Save Silver
silver_df.write.format("delta").mode("overwrite").saveAsTable("news_silver")
