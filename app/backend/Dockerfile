# Imagen base de Python
FROM python:3.11

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar dependencias
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt


# Copiar el código del backend
COPY . .

# Exponer el puerto del backend
EXPOSE 8900

# Comando de inicio
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8900"]