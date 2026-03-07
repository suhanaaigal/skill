from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

import requests
import pandas as pd


default_args = {
    "owner": "john",
    "depends_on_past": False,
    "start_date": datetime(2026, 3, 7),
}

dag = DAG(
    dag_id="spotify_playlist_pipeline",
    default_args=default_args,
    schedule_interval=timedelta(days=1),
    catchup=False,
)


def fetch_playlist():
    url = "https://raw.githubusercontent.com/rushi4git/spotify-playlist-data/refs/heads/main/spotify_playlist.json"
    response = requests.get(url)
    data = response.json()

    df = pd.DataFrame(data["tracks"])

    df.to_csv("/opt/airflow/playlist_raw.csv", index=False)

    print("Raw playlist saved")


def transform_playlist():

    df = pd.read_csv("/opt/airflow/playlist_raw.csv")

    df["duration_minutes"] = df["duration_ms"] / 60000
    df["release_year"] = pd.to_datetime(df["release_date"]).dt.year

    df = df.drop_duplicates()
    df = df.fillna("Unknown")

    def category(pop):
        if pop <= 40:
            return "Low"
        elif pop <= 70:
            return "Medium"
        else:
            return "High"

    df["popularity_category"] = df["popularity"].apply(category)

    df.to_csv("/opt/airflow/playlist_transformed.csv", index=False)

    print("Transformed playlist saved")


fetch_task = PythonOperator(
    task_id="fetch_playlist",
    python_callable=fetch_playlist,
    dag=dag,
)

transform_task = PythonOperator(
    task_id="transform_playlist",
    python_callable=transform_playlist,
    dag=dag,
)

fetch_task >> transform_task


