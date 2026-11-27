import pendulum
from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator

with DAG(
    dag_id='test_local_postgres_connection',
    start_date=pendulum.today('UTC').add(days=-1),
    schedule=None,
    catchup=False,
    tags=['test', 'postgres'],
) as dag:
    create_table_task = SQLExecuteQueryOperator(
        task_id='create_test_table',
        conn_id='local_postgres_dwh',
        sql="""
            CREATE TABLE IF NOT EXISTS test_airflow_table_new (
                id SERIAL PRIMARY KEY,
                message VARCHAR(255)
            );
        """
    )

    insert_data_task = SQLExecuteQueryOperator(
        task_id='insert_test_data',
        conn_id='local_postgres_dwh',
        sql="INSERT INTO test_airflow_table_new (message) VALUES ('Hello from Airflow!');"
    )

    create_table_task >> insert_data_task