
import datetime

from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator


def hello_world():
    print("Hello world")


default_args = {
    'start_date': datetime.datetime(2000, 1, 1),
    'retries': 1,
    'retry_delay': datetime.timedelta(minutes=5),
}

dag = DAG(
    'basic_dag_with_dependancy',
    default_args=default_args,
    description='Basic DAG',
    schedule='*/10 * * * *',
    max_active_runs=2,
    catchup=False,
    dagrun_timeout=datetime.timedelta(minutes=10),
)

# Bash Operator
bash_operator = BashOperator(
    task_id='task-1',
    bash_command='echo test',
    dag=dag,
)

# Python Operator
python_operator = PythonOperator(
    task_id='task-2',
    python_callable=hello_world,
    dag=dag,
)

bash_operator >> python_operator