# big-data-analyst
# Distributed Big Data Simulation (HDFS & MapReduce)

This project simulates a **Distributed File System (DFS)** and **MapReduce** framework using Docker containers. It demonstrates how large files are ingested, split into blocks, distributed across multiple DataNodes, and processed in parallel.

## 🚀 Features
* **HDFS Simulation:** Chunks files into **1KB blocks**.
* **Dockerized Architecture:** 1 NameNode and 3 DataNodes (dn1, dn2, dn3).
* **Real-world Dataset:** Processed the `StudentPerformanceFactors.csv` from Kaggle.
* **Parallel MapReduce:** Performs a distributed word count across all nodes.
* **Automated Simulation:** A single shell script to trigger the entire pipeline.

## 🏗️ Architecture
The system consists of:
1.  **NameNode:** Orchestrates the cluster and manages metadata.
2.  **DataNodes:** Three nodes where the actual data blocks reside.
3.  **Ingestion Engine:** Splits the input file and distributes blocks using a **Round-Robin** algorithm.

## 🛠️ Setup and Usage

### Prerequisites
* Docker and Docker Compose
* Python 3.x

### Running the Simulation
1.  **Upload the dataset:** Ensure `StudentPerformanceFactors.csv` is in the root directory.
2.  **Run the master script:**
    ```bash
    bash run_simulation.sh
    ```
    This script will:
    * Start the Docker containers.
    * Run `ingest.py` to chunk and distribute the data.
    * Run `master.py` to execute the MapReduce job.

## 📊 Results (Sample Output)
During the latest run, the system processed **627 blocks** from the dataset:
* **Total Word Count:** 10,433
* **Node Distribution:**
    * **Node 1:** 3,485 words
    * **Node 2:** 3,500 words
    * **Node 3:** 3,448 words

## 📁 Project Structure
* `docker-compose.yml`: Defines the multi-container setup.
* `ingest.py`: Handles the 1KB block splitting and distribution.
* `master.py`: The MapReduce coordinator.
* `run_simulation.sh`: Automation script.
* `StudentPerformanceFactors.csv`: Input dataset from Kaggle.