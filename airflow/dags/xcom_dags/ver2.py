from airflow.decorators import dag, task
from datetime import datetime


@dag(start_date=datetime(2025, 2, 9),  
    schedule='@daily', 
    description='xcom short method',)

def xcom_dag_ver2():

    @task
    def task_a():
        val = 42
        return val

    @task
    def task_b(val: int):
        print(val)

    val = task_a()
    task_b(val)

xcom_dag_ver2() 