from datetime import datetime
from airflow.decorators import dag, task
from airflow.utils.context import Context

@dag(start_date=datetime(2025, 2, 9),  
    schedule='@daily', 
    description='xcom long method',)

def xcom_dag_ver1():
    @task
    def task_a(**context: Context):
        val = 42
        context['ti'].xcom_push(key='my_key', value=val)

    @task
    def task_b(**context: Context):
        val = context['ti'].xcom_pull(task_ids='task_a', key='my_key')
        print(val)

    task_a() >> task_b()

xcom_dag_ver1() 