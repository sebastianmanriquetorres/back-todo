Guía rápida para desplegar en Render.com

1) Añade el repositorio a Render (New -> Web Service).

2) Configura los siguientes valores en el formulario de creación:
   - Environment: "Python"
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app --bind 0.0.0.0:$PORT`
   - Root Directory: `backend` (si Render detecta raíz del repo, asegúrate de seleccionar la carpeta `backend`)

3) Variables de entorno (Environment > Environment Variables):
   - `DB_HOST` : tu host MySQL
   - `DB_USER` : usuario de BD
   - `DB_PASSWORD` : contraseña
   - `DB_NAME` : nombre de la base de datos
   - `DB_PORT` : puerto de la base de datos (por defecto 3306)
   - `FLASK_DEBUG` : `False` (en producción)

4) Opcional: si el script `script.sql` aún no fue ejecutado, conéctate a tu instancia MySQL y aplica `script.sql`.

5) Deploy: guarda y despliega. Render ejecutará `pip install -r requirements.txt` y luego iniciará `gunicorn`.

Notas:
- El archivo `Procfile` incluido permite que Render (y otros PaaS) conozcan el comando para iniciar la aplicación.
- Asegúrate de que la base de datos esté accesible desde Render (típicamente habilitada por proveedor de BD).
- Si usas un servicio externo de MySQL (Railway, PlanetScale, etc.), pega los valores de conexión en las variables de entorno.

Problemas comunes:
- Error de conexión a la BD: verifica IP/host, puerto y que el servicio permita conexiones salientes desde Render.
- Paquetes faltantes: asegúrate de que `requirements.txt` lista `gunicorn` y `mysql-connector-python`.
