import psycopg2
from psycopg2 import sql


DB_CONFIG = {
    "dbname": "biblitech",
    "user": "postgres",
    "password": "postgres",
    "host": "localhost",
    "port": "5432",
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)
