# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "bb43f161-5b82-4892-a5ea-2b0eed9335b9",
# META       "default_lakehouse_name": "bronze_lh",
# META       "default_lakehouse_workspace_id": "b5c6bd3f-4df4-4ad0-8c03-fc406733b51a",
# META       "known_lakehouses": [
# META         {
# META           "id": "bb43f161-5b82-4892-a5ea-2b0eed9335b9"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# Configuration for each CSV file in Files/sharepoint and its target Delta table
files = [
    {"file": "raw_sales.csv", "table": "raw_sales", "has_headers": False},
    {"file": "raw_orders.csv", "table": "raw_orders", "has_headers": True}
]

for item in files:
    path = f"Files/sharepoint/{item['file']}"
    
    # 1. Read raw CSV as strings (keeps Bronze raw and avoids type-casting errors)
    df = (
        spark.read
        .option("header", str(item["has_headers"]).lower())
        .option("inferSchema", "false")
        .csv(path)
    )
    
    # 2. Rename columns to Prop_n only for files with missing/empty headers
    if not item["has_headers"]:
        clean_columns = [f"Prop_{i}" for i in range(len(df.columns))]
        df = df.toDF(*clean_columns)
    
    # 3. Save as a managed Delta table in Tables/dbo
    (
        df.write
        .format("delta")
        .mode("overwrite")
        .option("overwriteSchema", "true")
        .saveAsTable(item["table"])
    )
    
    print(f"Table '{item['table']}' loaded into Tables/dbo ({df.count()} rows).")
    print(f"Columns: {', '.join(df.columns)}")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
