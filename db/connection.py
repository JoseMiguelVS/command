import psycopg2
from psycopg2.extras import RealDictCursor

def get_connection():
    return psycopg2.connect(
        dbname="tasksdb",
        user="postgres",
        password="200501",
        host="localhost",
        port="5433",
        cursor_factory=RealDictCursor
    )
