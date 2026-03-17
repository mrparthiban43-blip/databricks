# Databricks notebook source
# DBTITLE 1,Verify secret from Databricks
dbutils.secrets.get("news-scope-v2", "news-api-key")

# COMMAND ----------

# DBTITLE 1,Call NewsAPI using the secret
import requests

api_key = dbutils.secrets.get("news-scope-v2", "news-api-key")

url = "https://newsapi.org/v2/top-headlines"

countries = ["us", "in", "gb"]

all_articles = []

for country in countries:
    for page in range(1, 4):  # get multiple pages
        params = {
            "country": country,
            "apiKey": api_key,
            "pageSize": 100,
            "page": page
        }

        response = requests.get(url, params=params)
        data = response.json()

        if data["status"] == "ok":
            for article in data["articles"]:
                article["country"] = country
                all_articles.append(article)

print(f"Total articles: {len(all_articles)}")

# COMMAND ----------

# Convert list → Spark DataFrame
df = spark.createDataFrame(all_articles)

# Save as JSON (Bronze layer)
df.write.mode("overwrite").json("/mnt/raw/news/")
