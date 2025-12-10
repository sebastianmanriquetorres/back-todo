from flask import Flask, jsonify, request
from flask_cors import CORS
from db import init_db, get_all_tasks, create_task, update_task, delete_task, get_task
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
CORS(app)

# Inicializar base de datos
init_db()

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Obtiene todas las tareas"""
    try:
        tasks = get_all_tasks()
        return jsonify(tasks), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/tasks', methods=['POST'])
def create_new_task():
    """Crea una nueva tarea"""
    try:
        data = request.get_json()
        
        if not data or 'title' not in data:
            return jsonify({'error': 'El título es requerido'}), 400
        
        task_id = create_task(data['title'], data.get('description', ''))
        task = get_task(task_id)
        
        return jsonify(task), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_existing_task(task_id):
    """Actualiza una tarea"""
    try:
        data = request.get_json()
        
        # Verificar que la tarea existe
        task = get_task(task_id)
        if not task:
            return jsonify({'error': 'Tarea no encontrada'}), 404
        
        update_task(
            task_id,
            title=data.get('title'),
            description=data.get('description'),
            completed=data.get('completed')
        )
        
        updated_task = get_task(task_id)
        return jsonify(updated_task), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_existing_task(task_id):
    """Elimina una tarea"""
    try:
        # Verificar que la tarea existe
        task = get_task(task_id)
        if not task:
            return jsonify({'error': 'Tarea no encontrada'}), 404
        
        delete_task(task_id)
        return jsonify({'message': 'Tarea eliminada correctamente'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Verifica que el servidor esté funcionando"""
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    # En Render (y otros hosts) el puerto se pasa por la variable de entorno PORT
    port = int(os.getenv('PORT', 5000))
    host = '0.0.0.0'
    debug_env = os.getenv('FLASK_DEBUG', 'False')
    debug = str(debug_env).lower() in ('1', 'true', 'yes')
    app.run(host=host, port=port, debug=debug)
