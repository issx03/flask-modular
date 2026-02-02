#!/bin/bash
echo "--- Iniciando prueba automática de la API ---"

echo "Petición a /api/status:"
curl -i http://localhost:8080/api/status
echo -e "\n"

echo "Petición a /api/ping:"
curl -i http://localhost:8080/api/ping
echo -e "\n"

echo "--- Prueba finalizada ---"