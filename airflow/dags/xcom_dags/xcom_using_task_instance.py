from airflow.decorators import dag, task
from datetime import datetime

@dag(
    start_date=datetime(2025, 2, 9),  
    schedule='@daily', 
    description='Demonstrates XCom push and pull using the TaskInstance (ti) method to explicitly share a single value between tasks',
)
def xcom_task_instance_dag():

    @task
    def push_value_to_xcom(ti):
        # Explicitly pushing a single integer value to XCom using ti.xcom_push
        val = 42
        ti.xcom_push(key='my_key', value=val)

    @task
    def pull_and_print_xcom_value(ti):
        # Pulling the value pushed by push_value_to_xcom using ti.xcom_pull
        ti.xcom_pull(task_ids='push_value_to_xcom', key='my_key')

    val = push_value_to_xcom()
    pull_and_print_xcom_value(val)

xcom_task_instance_dag()