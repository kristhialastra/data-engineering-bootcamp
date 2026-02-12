from airflow.decorators import dag, task
from datetime import datetime

@dag(start_date=datetime(2025, 2, 9),  
    schedule='@daily', 
    description='xcom ti method',)

def xcom_dag_ver3_mto():

    @task
    def task_a(ti):
        val = {
            "val_1": 42,
            "val_2": 43
        }
        # ^^ must be json serializable, because it will be stored in the database. mag-eerror if not.
        #sqlite, until 2 gb. postgres, until 1 gb only. mysql, 64mb only.
        ti.xcom_push(key='my_key', value=val)

    @task
    def task_b(ti):
        vals = ti.xcom_pull(task_ids='task_a', key='my_key')
        print(vals)

    task_a() >> task_b()
    
xcom_dag_ver3_mto() 