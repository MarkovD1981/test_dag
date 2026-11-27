# Airflow + PostgreSQL Demo Project

проект для оркестрации ETL-задач в Apache Airflow: создание схем и таблиц, загрузка данных, кастомные операторы. Проект спроектирован так, чтобы его можно было склонировать и запустить одной командой (при наличии Docker).

## 🚀 Быстрый старт

### Требования
- Docker и Docker Compose
- ~4–6 ГБ свободного места на диске (образы + тома)

### Запуск
```bash
git clone https://github.com/MarkovD1981/test_dag.git
cd test_dag
docker compose up -d

