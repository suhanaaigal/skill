# Spotify Playlist ETL Pipeline using Apache Airflow

## Project Overview

This project demonstrates a simple **ETL (Extract, Transform, Load) pipeline** using **Apache Airflow** and **Python**. The pipeline fetches playlist data from a **GitHub-hosted JSON dataset**, processes it, and converts it into structured CSV files.

The pipeline automates the following steps:

1. **Extract** playlist data from a GitHub raw data link.
2. **Transform** the dataset using Python and Pandas.
3. **Load/Save** the processed data as CSV files.

The entire workflow is orchestrated using **Apache Airflow DAGs** and executed in a **Docker-based environment**.

---

# Pipeline Architecture

```text
GitHub Dataset
      │
      ▼
Fetch Playlist Task
      │
      ▼
playlist_raw.csv
      │
      ▼
Transform Playlist Task
      │
      ▼
playlist_transformed.csv
```

The workflow ensures that the **transformation task runs only after the extraction task completes successfully**.

---

# Technologies Used

| Technology     | Purpose                   |
| -------------- | ------------------------- |
| Python         | Data processing           |
| Apache Airflow | Workflow orchestration    |
| Docker         | Containerized environment |
| Pandas         | Data transformation       |
| GitHub         | Hosting dataset           |
| CSV            | Output data format        |

---

# Dataset Source

The playlist dataset is stored in a **GitHub repository** and accessed using a raw file URL.

Example:

```text
https://raw.githubusercontent.com/rushi4git/spotify-playlist-data/refs/heads/main/spotify_playlist.json
```

The pipeline fetches this dataset dynamically during execution.

Each record contains:

| Field        | Description                 |
| ------------ | --------------------------- |
| track_name   | Song name                   |
| artist_name  | Artist performing the track |
| album_name   | Album name                  |
| popularity   | Popularity score            |
| duration_ms  | Duration in milliseconds    |
| release_date | Release date                |

Example record:

```json
{
 "track_name": "Kesariya",
 "artist_name": "Arijit Singh",
 "album_name": "Brahmastra",
 "popularity": 90,
 "duration_ms": 245000,
 "release_date": "2022-09-09"
}
```

---

# Project Structure

```
spotify-airflow-project
│
├── dags
│   └── spotify_dag.py
│
├── data
│   ├── playlist_raw.csv
│   └── playlist_transformed.csv
│
├── docker-compose.yaml
│
└── README.md
```

Explanation:

**dags/**
Contains the Airflow DAG that defines the pipeline workflow.

**data/**
Stores generated CSV files.

**docker-compose.yaml**
Used to configure and run Airflow services in Docker.

---

# Workflow Implementation

The Airflow DAG contains **two main tasks** implemented using PythonOperator.

---

## Task 1: Fetch Playlist (Extract)

This task downloads playlist data from the GitHub raw URL.

Steps performed:

1. Send HTTP request to GitHub raw file link
2. Retrieve JSON dataset
3. Convert JSON data to a Pandas DataFrame
4. Save dataset as CSV

Output file:

```
playlist_raw.csv
```

---

## Task 2: Transform Playlist (Transform)

This task processes the raw dataset.

Steps performed:

1. Load the raw CSV dataset
2. Convert song duration from milliseconds to minutes
3. Sort songs based on popularity
4. Save the cleaned dataset

Output file:

```
playlist_transformed.csv
```

---

# Airflow DAG

The pipeline is implemented using an Airflow DAG.

DAG name:

```
spotify_playlist_pipeline
```

Task order:

```
fetch_playlist  →  transform_playlist
```

This dependency ensures proper execution order.

---

# Running the Project

## Step 1: Start Airflow Environment

Run the following command in the project directory:

```
docker compose up -d
```

This starts the following Airflow services:

* Webserver
* Scheduler
* Worker

---

## Step 2: Open Airflow Web Interface

Open a browser and navigate to:

```
http://localhost:8081
```

Login credentials:

```
Username: admin
Password: admin
```

---

## Step 3: Trigger the Pipeline

1. Locate the DAG **spotify_playlist_pipeline**
2. Enable the DAG
3. Click **Trigger DAG**

Airflow will start executing the pipeline tasks.

---

# Output

After successful execution, the following files are generated:

```
playlist_raw.csv
playlist_transformed.csv
```

These files contain structured and processed playlist data.

---

# Sample Output Columns

Final dataset contains:

```
track_name
artist_name
album_name
popularity
duration_ms
release_date
duration_min
```

The column **duration_min** is derived by converting milliseconds to minutes.

---

# Advantages of Using Airflow

* Automates data pipelines
* Manages task dependencies
* Provides monitoring through UI
* Supports scheduling and logging

Airflow is widely used in **data engineering workflows**.

---

# Future Enhancements

Possible improvements include:

* Integrating Spotify API for live data
* Loading processed data into a database
* Adding automated pipeline scheduling
* Creating dashboards for data visualization

---

# Conclusion

This project demonstrates how **Apache Airflow can orchestrate an ETL pipeline** that fetches data from a GitHub repository, processes it, and generates structured datasets.

The pipeline highlights how Airflow simplifies **workflow automation, dependency management, and monitoring in data engineering projects**.
