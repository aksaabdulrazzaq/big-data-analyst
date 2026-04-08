#!/bin/bash

# 1. Start the cluster
echo "Launching Docker Cluster..."
docker compose up -d

# Containers ko initialize hone ke liye thora time dena zaroori hai
echo "Waiting for containers to stabilize..."
sleep 3

# 2. Run Ingestion (Assignment 1 & 2)
# Humne yahan '/app/' path add kar dia hai
echo "Running Ingestion and Chunking..."
docker exec namenode python3 /app/ingest.py

# 3. Run MapReduce (Assignment 3)
echo "Running MapReduce..."
docker exec namenode python3 /app/master.py

# 4. Testing Phase (1 dataset)
echo "Running Validation Test on Dataset 5..."
echo "This is test data for validation" > data5.txt

# Dataset 5 ko bhi container ke folder context mein run karenge
docker exec namenode python3 /app/ingest.py
docker exec namenode python3 /app/master.py

echo "Simulation Completed Successfully!"