# 🧩 Backend – To-Do List API

Este repositorio contiene el **backend del proyecto To-Do List Full Stack**, desarrollado como una **API REST** encargada de la lógica de negocio y la persistencia de datos.

El backend se comunica con un frontend independiente y está preparado para ser desplegado en la nube usando **Railway o Render**.

---

## 📌 Rol del Backend en el Proyecto

Este backend es responsable de:

* Exponer una **API REST** para la gestión de tareas
* Conectarse a una base de datos **PostgreSQL**
* Gestionar operaciones **CRUD**
* Garantizar la persistencia de la información
* Servir como capa intermedia entre frontend y base de datos

El frontend del proyecto se encuentra en un repositorio separado.

---

## ⚙️ Funcionalidades

* Crear tareas
* Obtener listado de tareas
* Marcar tareas como completadas
* Eliminar tareas
* Conexión segura a base de datos

---

## 🛠️ Tecnologías Utilizadas

| Área                 | Tecnologías      |
| -------------------- | ---------------- |
| Lenguaje             | Python           |
| Framework            | Flask            |
| Base de Datos        | PostgreSQL       |
| Configuración        | Dotenv           |
| Deployment           | Railway / Render |
| Control de versiones | Git, GitHub      |

---

## 📂 Estructura del Proyecto

```bash
├── app.py              # Punto de entrada de la API
├── db.py               # Conexión a PostgreSQL
├── requirements.txt    # Dependencias del proyecto
├── runtime.txt         # Versión de Python
├── Procfile            # Configuración para despliegue
├── .env                # Variables de entorno
└── README.md
```

---

## 🔐 Variables de Entorno

Configura las siguientes variables en un archivo `.env` o directamente en Railway / Render:

```env
DB_HOST=tramway.proxy.rlwy.net
DB_USER=root
DB_PASSWORD=AXTxLbdYRDhKbCjCcGiuiLkjuWwmuglD
DB_NAME=railway
DB_PORT=35810
```

> ⚠️ **Importante:** Estas credenciales no deben publicarse en un entorno productivo real.

---

## 🔗 Endpoints de la API

| Método | Endpoint             | Descripción                  |
| ------ | -------------------- | ---------------------------- |
| GET    | /tasks               | Obtener todas las tareas     |
| POST   | /tasks               | Crear una nueva tarea        |
| PUT    | /tasks/<id>/complete | Marcar tarea como completada |
| DELETE | /tasks/<id>          | Eliminar tarea               |

### 📄 Ejemplo de Respuesta JSON

```json
{
  "id": 1,
  "title": "Mi primera tarea",
  "completed": false
}
```

---

## 🚀 Ejecución Local

1️⃣ Clona el repositorio:

```bash
git clone https://github.com/sebastianmanriquetorres/back-todo.git
```

2️⃣ Crea y activa un entorno virtual:

```bash
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\\Scripts\\activate     # Windows
```

3️⃣ Instala dependencias:

```bash
pip install -r requirements.txt
```

4️⃣ Configura el archivo `.env`

5️⃣ Ejecuta la aplicación:

```bash
python app.py
```

---

## ☁️ Deploy en la Nube

Este backend está configurado para desplegarse automáticamente en **Railway o Render**.

Pasos generales:

1. Conectar el repositorio desde GitHub
2. Configurar las variables de entorno
3. El servicio realiza el build y deploy automáticamente

---

## 🔮 Mejoras Futuras

* Validación de datos
* Manejo centralizado de errores
* Autenticación de usuarios
* Versionado de la API
* Pruebas automatizadas

---

## 👨‍💻 Autor

Desarrollado por **Sebastián Manrique** como práctica académica de **desarrollo Full Stack**.

🔗 Enlaces:

* GitHub: [https://github.com/sebastianmanriquetorres](https://github.com/sebastianmanriquetorres)
* Frontend (Netlify): [https://proyecto-sebastian-manrique.netlify.app](https://proyecto-sebastian-manrique.netlify.app)
* Backend desplegado: [https://bd-practicas-despliegue.onrender.com/](https://bd-practicas-despliegue.onrender.com/)

---

📘 *Repositorio enfocado exclusivamente en la capa backend del proyecto To-Do List.*
