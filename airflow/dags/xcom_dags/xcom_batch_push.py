from airflow.decorators import dag, task
from datetime import datetime

@dag(
    start_date=datetime(2025, 2, 9),  
    schedule='@daily', 
    description='Demonstrates XCom push and pull using the TaskInstance (ti) method to share data between tasks',
)
def xcom_batch_push_dag():

    @task
    def push_values_to_xcom(ti):
        val = {
            "val_1": 42,
            "val_2": 43
        }
        # Must be JSON serializable kasi stored sa database
        # sqlite: up to 2GB | postgres: up to 1GB | mysql: up to 64MB only
        ti.xcom_push(key='my_key', value=val)

    @task
    def pull_and_print_xcom_values(ti):
        vals = ti.xcom_pull(task_ids='push_values_to_xcom', key='my_key')
        print(vals)

    push_values_to_xcom() >> pull_and_print_xcom_values()
    
xcom_batch_push_dag()