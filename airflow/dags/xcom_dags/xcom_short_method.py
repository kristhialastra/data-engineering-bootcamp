from airflow.decorators import dag, task
from datetime import datetime

@dag(
    start_date=datetime(2025, 2, 9),  
    schedule='@daily', 
    description='Demonstrates XCom push and pull using the short method where values are shared automatically via task return values',
)
def xcom_short_method_dag():

    @task
    def push_value_via_return():
        # Short method -- no need to manually call xcom_push, returning the value handles it automatically
        val = 42
        return val

    @task
    def pull_and_print_returned_value(val: int):
        # Receives the value returned by push_value_via_return automatically via XCom
        print(val)

    val = push_value_via_return()
    pull_and_print_returned_value(val)

xcom_short_method_dag()