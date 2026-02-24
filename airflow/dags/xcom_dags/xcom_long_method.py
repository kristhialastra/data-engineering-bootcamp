from datetime import datetime
from airflow.decorators import dag, task
from airflow.utils.context import Context

@dag(
    start_date=datetime(2025, 2, 9),  
    schedule='@daily', 
    description='Demonstrates XCom push and pull using the long method via **context to share data between tasks',
)
def xcom_long_method_dag():

    @task
    def push_value_to_xcom(**context: Context):
        val = 42
        context['ti'].xcom_push(key='my_key', value=val)

    @task
    def pull_and_print_xcom_value(**context: Context):
        val = context['ti'].xcom_pull(task_ids='push_value_to_xcom', key='my_key')
        print(val)

    push_value_to_xcom() >> pull_and_print_xcom_value()

xcom_long_method_dag()