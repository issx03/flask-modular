# Reflexión Personal

### ¿Qué has aprendido en esta práctica?
- He aprendido a desacoplar la lógica de una aplicación Flask utilizando Blueprints, lo que permite una arquitectura más limpia.

- También he consolidado el uso de NGINX como proxy inverso para proteger y gestionar el tráfico hacia el servidor de aplicaciones Gunicorn.

### ¿Qué problemas encontraste?
- Al principio tuve problemas con la conexión entre NGINX y Flask porque puse mal el nombre del host en `proxy_pass`, pero lo solucioné verificando el nombre del servicio en el docker compose.

### ¿Cómo los resolviste?
- Revisando los logs con `docker compose logs` y asegurándome de que ambos contenedores estaban en la misma red creada por Docker Compose.