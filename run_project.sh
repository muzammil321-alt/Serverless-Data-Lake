#!/bin/bash

echo "🚀 Starting Serverless Data Lake Infrastructure..."
docker compose up -d

echo "⏳ Waiting for Hadoop to boot up (20s)..."
sleep 20

echo "📁 Creating HDFS directories..."
docker exec -it namenode hdfs dfs -mkdir -p /user/data_lake/raw

echo "📥 Ingesting Raw Data..."
docker cp datasets/sales_data.csv namenode:/tmp/sales_data.csv
docker exec -it namenode hdfs dfs -put -f /tmp/sales_data.csv /user/data_lake/raw/

echo "🧠 Running Spark ETL Process..."
docker exec -it spark-master /spark/bin/spark-submit --master spark://spark-master:7077 /data/scripts/etl_process.py

echo "📊 Starting Streamlit Dashboard..."
streamlit run app.py --server.port 8501 --server.address 0.0.0.0