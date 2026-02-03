# Comprobación Técnica

### 1. ¿Qué puerto usa Gunicorn?
- Gunicorn se ejecuta en el puerto interno **8000** dentro del contenedor `web`.

### 2. ¿Qué hace el archivo nginx_app.conf?
- Configura NGINX para escuchar en el puerto 80 y redirigir (proxy_pass) todas las peticiones hacia el servicio `web` en el puerto 8000. 

- Además, añade la cabecera `X-Proxied-By: NGINX-P12` a las respuestas.

### 3. ¿Dónde se escriben los logs?
- Se escriben en el archivo `logs/app.log`. 

- Gracias al volumen configurado en docker-compose, este archivo es accesible desde la carpeta del proyecto en el host.

### 4. ¿Para qué sirve wsgi.py?
- Es el punto de entrada para el servidor de producción (Gunicorn). Importa (`create_app`) y crea la instancia `app` que Gunicorn servirá.