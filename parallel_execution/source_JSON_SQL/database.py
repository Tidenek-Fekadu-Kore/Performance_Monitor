import psycopg2
import logging
import os



def connect_to_database(dbname, user, password, host, port):
    try:
        conn = psycopg2.connect(dbname=dbname, user=user, password=password, host=host, port=port)
        return conn
    except Exception as e:
        logging.error(f"Error connecting to database: {e}")
        return None

def execute_queries(conn, queries):
    try:
        cur = conn.cursor()
        for query in queries:
            cur.execute(query)
        conn.commit()
        cur.close()
    except Exception as e:
        logging.error(f"Error executing queries: {e}")
        conn.rollback()

def read_queries_from_file(file_path):
    try:
        with open(file_path, 'r') as file:
            queries = file.read().split(';')
            queries = [query.strip() for query in queries if query.strip()]
            return queries
    except Exception as e:
        logging.error(f"Error reading queries from file: {e}")
        return []

def clear_database_cache(conn):
    """
    Clears the database cache (PostgreSQL specific command).
    This will discard all cached plans and data in PostgreSQL.
    """
    try:
        with conn.cursor() as cursor:
            cursor.execute("DISCARD ALL;")  # Clears cache and plans in PostgreSQL
            conn.commit()
        logging.info("Database cache cleared.")
    except Exception as e:
        logging.error(f"Error clearing database cache: {e}")


