from airflow.decorators import dag, task
from datetime import datetime

@dag(start_date=datetime(2025, 2, 9),  
    schedule='@daily', 
    description='xcom ti method',)

def xcom_dag_ver3():

    @task
    def task_a(ti):
        val = 42
        ti.xcom_push(key='my_key', value=val)

    @task
    def task_b(ti):
        ti.xcom_pull(task_ids='task_a', key='my_key')

    val = task_a()
    task_b(val)
    
xcom_dag_ver3() 