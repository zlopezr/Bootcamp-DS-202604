import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

load_dotenv()

def get_config():
    return {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': int(os.getenv('DB_PORT', '3306')),
        'user': os.getenv('DB_USER', 'root'),
        'password': os.getenv('DB_PASSWORD', ''),
        'database': os.getenv('DB_NAME', '')
    }

def test_connection(cfg):
    try:
        conn = mysql.connector.connect(
            host=cfg['host'],
            port=cfg['port'],
            user=cfg['user'],
            password=cfg['password'],
            database=cfg['database']
        )
        if conn.is_connected():
            server_info = conn.get_server_info()
            cursor = conn.cursor()
            cursor.execute("SELECT DATABASE();")
            db = cursor.fetchone()
            cursor.close()
            conn.close()
            return True, f"Conectado a MySQL {server_info}, DB: {db[0]}"
        else:
            return False, "No se pudo conectar"
    except Error as e:
        return False, str(e)

if __name__ == "__main__":
    cfg = get_config()
    ok, msg = test_connection(cfg)
    if ok:
        print("Éxito:", msg)
    else:
        print("Error:", msg)
