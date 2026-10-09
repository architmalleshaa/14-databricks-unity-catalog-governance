# Databricks notebook source
from pyspark.sql import functions as F
from delta.tables import DeltaTable

catalog_name = dbutils.widgets.get("catalog_name") if dbutils.widgets.getArgument("catalog_name", "") else "archit_portfolio"
schema_name = dbutils.widgets.get("schema_name") if dbutils.widgets.getArgument("schema_name", "") else "fleet_governance"
full_schema = f"`{catalog_name}`.`{schema_name}`"

spark.sql(f"CREATE CATALOG IF NOT EXISTS `{catalog_name}` COMMENT 'Independent portfolio governance project'")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {full_schema} COMMENT 'Governed fleet telemetry'")
spark.sql(f"USE CATALOG `{catalog_name}`")
spark.sql(f"USE SCHEMA `{schema_name}`")

source = (spark.range(0, 1000)
    .withColumn("event_id", F.format_string("evt-%06d", F.col("id")))
    .withColumn("vehicle_id", F.format_string("vehicle-%02d", F.col("id") % 25))
    .withColumn("event_time", F.timestamp_seconds(F.lit(1791460800) + F.col("id")))
    .withColumn("speed_mph", F.round(F.lit(35.0) + (F.col("id") % 40), 2))
    .withColumn("engine_temp_f", F.round(F.lit(175.0) + (F.col("id") % 50), 2))
    .drop("id"))

target_name = f"{full_schema}.fleet_telemetry"
spark.sql(f"""CREATE TABLE IF NOT EXISTS {target_name} (
  event_id STRING NOT NULL,
  vehicle_id STRING NOT NULL,
  event_time TIMESTAMP NOT NULL,
  speed_mph DOUBLE,
  engine_temp_f DOUBLE,
  ingested_at TIMESTAMP
) USING DELTA TBLPROPERTIES ('delta.enableChangeDataFeed' = 'true')""")

source = source.withColumn("ingested_at", F.current_timestamp())
target = DeltaTable.forName(spark, target_name)
(target.alias("target").merge(source.alias("source"), "target.event_id = source.event_id")
    .whenMatchedUpdateAll().whenNotMatchedInsertAll().execute())

spark.sql(f"ALTER TABLE {target_name} SET TAGS ('classification' = 'internal', 'data_domain' = 'fleet')")
assert spark.table(target_name).select("event_id").distinct().count() == spark.table(target_name).count()
