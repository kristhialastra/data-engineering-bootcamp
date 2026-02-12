#Practice: Creating your second data pipeline
#Instructions 

from airflow.decorators import dag, task
from airflow.operators.bash import BashOperator
from datetime import datetime

"""Step 1: Defining the DAG
Create a dag file check_dag.py. Then, define a DAG with the identifier check_dag.

We expect check_dag to run every day at midnight from the 1st of January 2025. 

Also, the DAG should have the following description "DAG to check data" and belongs to the data_engineering team."""

@dag(
    start_date=datetime(2025, 1, 1),  # Kailan pwede mag-start
    schedule='@daily',  # Mag-run once a day
    description='DAG to check data',
    tags = ['data_engineering'])

def check_dag():

    """Step 2: Creating the Tasks
    We want to add three tasks to this DAG.
    The first task executes the Bash command: echo "Hi there!" >/tmp/dummy, to create a file dummy in the tmp directory with "Hi there!". The task's name should be create_file
    Use the @task.bash decorator for Bash commands.
    The second task executes the Bash command: test -f /tmp/dummy, to verify that the file dummy exists in the tmp directory. The task's name should be check_file
    The third task executes the Python function:
    print(open('/tmp/dummy', 'rb').read())
    to read and print on the standard output the content of the dummy file."""

    create_file = BashOperator(
        task_id='create_file',
        bash_command="echo 'Hi there!' > /tmp/dummy"
    )
    
    check_file = BashOperator(
        task_id='check_file',
        bash_command="test -f /tmp/dummy"
    )

    @task
    def read_file():
        print(open('/tmp/dummy', 'rb').read())

    """Step 3: Defining the dependencies
    You should define the dependencies to get the order of execution:"""
    read = read_file()
    create_file >> check_file >> read

check_dag()

