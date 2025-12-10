import psycopg2

def get_connection():
    return psycopg2.connect(
        host="postgres",       # nombre del servicio en docker-compose
        user="admin",          # POSTGRES_USER
        password="admin123",   # POSTGRES_PASSWORD
        database="mi_pasteleria"        # POSTGRES_DB
    )