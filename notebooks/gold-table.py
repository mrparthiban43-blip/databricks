# Databricks notebook source
# DBTITLE 1,transformations
gold_df = spark.table("news_silver")

gold_df = gold_df.select(
    "url",
    "source",
    "published_at",
    "full_text"
)

# COMMAND ----------

# DBTITLE 1,(important for vector search
from pyspark.sql.functions import monotonically_increasing_id

gold_df = gold_df.withColumn("id", monotonically_increasing_id())

# COMMAND ----------

# DBTITLE 1,Gold
gold_df.write.format("delta").mode("overwrite").saveAsTable("news_gold")
