sql_create ="""
            CREATE TABLE IF NOT EXISTS test_airflow_table_new (
                id SERIAL PRIMARY KEY,
                message VARCHAR(255)
            );
        """