from airflow import DAG
from datetime import datetime

# 👇 import your custom operator
from custom_beam import CustomBeamRunPythonPipelineOperator

with DAG(
    dag_id="beam_dataflow_test",
    start_date=datetime(2024, 1, 1),
    schedule_interval=None,
    
) as dag:

    run_pipeline = CustomBeamRunPythonPipelineOperator(
        task_id="run_beam_pipeline",
        py_file="gs://replicate-70049389/pipeline.py",
        runner="DataflowRunner",
        pipeline_options={
            "project": "cts13-yemireddyc",
            "region": "us-central1",
            "temp_location": "gs://replicate-70049389/temp/",
        },
        deferrable=True,  # keep False for now
    )