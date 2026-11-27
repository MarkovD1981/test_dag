import pendulum
from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator

with DAG(
    dag_id='test_local_postgres_connection_schema_2',
    start_date=pendulum.today('UTC').add(days=-1),
    schedule=None,
    catchup=False,
    tags=['test', 'postgres'],
) as dag:
    create_schema_task = SQLExecuteQueryOperator(
        task_id='create_schema',
        conn_id='local_postgres_dwh',
        sql="CREATE SCHEMA IF NOT EXISTS novay_dag;"
    )

    create_table_task = SQLExecuteQueryOperator(
        task_id='create_test_table',
        conn_id='local_postgres_dwh',
        sql="""
            CREATE TABLE IF NOT EXISTS novay_dag.test_airflow_table (
                id SERIAL PRIMARY KEY,
                message VARCHAR(255)
            );
        """
    )

    insert_data_task = SQLExecuteQueryOperator(
        task_id='insert_test_data',
        conn_id='local_postgres_dwh',
        sql="INSERT INTO novay_dag.test_airflow_table (message) VALUES ('Hello from Airflow!');"
    )

    create_schema_task >> create_table_task >> insert_data_task