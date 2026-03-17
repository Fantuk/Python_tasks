import mysql.connector

try:
    from gui_app.config import SERVER, PORT, DATABASE, USERNAME, PASSWORD
except ImportError:
    from config import SERVER, PORT, DATABASE, USERNAME, PASSWORD

TABLE_NAME = "tasks"


def get_connection():
    return mysql.connector.connect(
        host=SERVER,
        port=PORT,
        user=USERNAME,
        password=PASSWORD,
        database=DATABASE,
        charset="utf8mb4",
    )


def create_table():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        f"""
        CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
            id INT PRIMARY KEY AUTO_INCREMENT,
            title VARCHAR(300) NOT NULL,
            status VARCHAR(50) NOT NULL DEFAULT 'todo'
        )
        """
    )
    conn.commit()
    cur.close()
    conn.close()


def fetch_all():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(f"SELECT id, title, status FROM {TABLE_NAME} ORDER BY id")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


def add_task(title, status="todo"):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(f"INSERT INTO {TABLE_NAME} (title, status) VALUES (%s, %s)", (title, status))
    conn.commit()
    last_id = cur.lastrowid
    cur.close()
    conn.close()
    return last_id


def update_task(task_id, title, status):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        f"UPDATE {TABLE_NAME} SET title = %s, status = %s WHERE id = %s",
        (title, status, task_id),
    )
    conn.commit()
    cur.close()
    conn.close()


def delete_task(task_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(f"DELETE FROM {TABLE_NAME} WHERE id = %s", (task_id,))
    conn.commit()
    cur.close()
    conn.close()
