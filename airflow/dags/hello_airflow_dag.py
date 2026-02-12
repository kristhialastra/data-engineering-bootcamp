from airflow.decorators import dag, task
from datetime import datetime

# @dag - ginagawang DAG yung function
@dag(
    start_date=datetime(2026, 2, 5),  # Kailan pwede mag-start
    schedule='@daily',  # Mag-run once a day
    catchup=False,  # Huwag mag-run ng past dates
)
def hello_airflow_dag():
    
    # @task - ginagawang Airflow task yung function
    @task
    def say_hello():
        print("Hello Airflow from task!")
    
    # Tawag yung task para ma-run
    say_hello()

# Register the DAG
hello_airflow_dag()