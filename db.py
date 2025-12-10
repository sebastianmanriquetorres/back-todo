import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

load_dotenv()

# Configuración de MySQL
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'switchyard.proxy.rlwy.net'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'AsrselLBHlhwuBVPLuVKjEVCnTcHbpiy'),
    'database': os.getenv('DB_NAME', 'railway'),
    'port': int(os.getenv('DB_PORT', 39225))
}

def get_connection():
    """Obtiene una conexión con la base de datos MySQL"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print(f"Error al conectar a MySQL: {e}")
        raise

def init_db():
    """Inicializa la base de datos y crea la tabla si no existe"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                description LONGTEXT,
                completed BOOLEAN DEFAULT FALSE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        print("Base de datos inicializada correctamente")
    except Error as e:
        print(f"Error al inicializar la base de datos: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def get_all_tasks():
    """Obtiene todas las tareas"""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM tasks ORDER BY created_at DESC')
        tasks = cursor.fetchall()
        return tasks
    except Error as e:
        print(f"Error al obtener tareas: {e}")
        return []
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def create_task(title, description=''):
    """Crea una nueva tarea"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO tasks (title, description) VALUES (%s, %s)',
            (title, description)
        )
        conn.commit()
        task_id = cursor.lastrowid
        return task_id
    except Error as e:
        print(f"Error al crear tarea: {e}")
        raise
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def update_task(task_id, title=None, description=None, completed=None):
    """Actualiza una tarea"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        updates = []
        params = []
        
        if title is not None:
            updates.append('title = %s')
            params.append(title)
        if description is not None:
            updates.append('description = %s')
            params.append(description)
        if completed is not None:
            updates.append('completed = %s')
            params.append(completed)
        
        if updates:
            params.append(task_id)
            query = f'UPDATE tasks SET {", ".join(updates)} WHERE id = %s'
            cursor.execute(query, params)
            conn.commit()
    except Error as e:
        print(f"Error al actualizar tarea: {e}")
        raise
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def delete_task(task_id):
    """Elimina una tarea"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM tasks WHERE id = %s', (task_id,))
        conn.commit()
    except Error as e:
        print(f"Error al eliminar tarea: {e}")
        raise
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

def get_task(task_id):
    """Obtiene una tarea específica"""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM tasks WHERE id = %s', (task_id,))
        task = cursor.fetchone()
        return task
    except Error as e:
        print(f"Error al obtener tarea: {e}")
        return None
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
