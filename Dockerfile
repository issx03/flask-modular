FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Creamos el directorio de logs si no existe
RUN mkdir -p logs

# Exponemos el puerto de Gunicorn (interno)
EXPOSE 8000

# Comando de arranque con Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "wsgi:app"]