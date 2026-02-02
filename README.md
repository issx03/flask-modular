# Práctica 12: App Flask Modular

Proyecto de API RESTful modularizada con Flask, servida por Gunicorn y expuesta a través de un proxy inverso NGINX.

## 📋 Descripción

Aplicación Flask con arquitectura modular utilizando Blueprints, desplegada con Docker Compose. La aplicación cuenta con:
- Arquitectura modular con Blueprints para separación de responsabilidades
- API RESTful con endpoints JSON
- Servidor de aplicaciones Gunicorn
- Proxy inverso NGINX
- Sistema de logging persistente
- Tests automatizados con pytest

## 🏗️ Arquitectura

```
Cliente (puerto 8080)
       ↓
  NGINX Proxy (puerto 80)
       ↓
Gunicorn (puerto 8000)
       ↓
  Flask App (Blueprints)
```

### Estructura del Proyecto

```
P12_IssaElMokadem/
├── app/
│   ├── __init__.py          # Factory de la aplicación Flask
│   ├── routes.py            # Blueprint de rutas web
│   └── api/
│       ├── __init__.py
│       └── endpoints.py     # Blueprint de API RESTful
├── docker/
│   └── nginx_app.conf       # Configuración NGINX
├── logs/
│   └── app.log              # Logs de la aplicación (persistente)
├── tests/                   # Tests con pytest
├── docker-compose.yml       # Orquestación de contenedores
├── Dockerfile               # Imagen de la aplicación
├── requirements.txt         # Dependencias Python
├── wsgi.py                  # Punto de entrada para Gunicorn
└── README.md                # Este archivo
```

## 🚀 Instalación y Uso

### Requisitos Previos
- Docker
- Docker Compose

### Arrancar el Proyecto

```bash
# Construir y arrancar los contenedores en segundo plano
docker compose up -d --build
```

La aplicación estará disponible en: **http://localhost:8080**

### Detener el Proyecto

```bash
docker compose down
```

## 🌐 Endpoints Disponibles

### Rutas Web
- **GET /** - Página de bienvenida
- **GET /info** - Información de la instancia (hostname)

### API RESTful
- **GET /api/status** - Estado del servicio
  ```json
  {"status": "ok"}
  ```
- **GET /api/ping** - Health check
  ```json
  {"response": "pong"}
  ```
- **GET /api/items** - Lista de items de ejemplo
  ```json
  ["item1", "item2", "item3"]
  ```

## 🧪 Tests

```bash
# Ejecutar tests
pytest
```

## 📝 Logging

Los logs de la aplicación se almacenan en `logs/app.log` y son persistentes gracias al volumen de Docker. Cada petición a los endpoints de la API se registra automáticamente.

Para ver los logs en tiempo real:

```bash
# Logs de la aplicación Flask
docker compose logs -f web

# Logs del proxy NGINX
docker compose logs -f nginx
```

## 🔧 Configuración

### Puertos
- **8080** - Puerto expuesto al host (NGINX)
- **80** - Puerto interno de NGINX
- **8000** - Puerto interno de Gunicorn

### Contenedores
- **flask_app_p12** - Aplicación Flask + Gunicorn
- **nginx_proxy_p12** - Proxy inverso NGINX
