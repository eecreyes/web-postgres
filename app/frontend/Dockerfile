# Imagen base de Node
FROM node:18

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar dependencias
COPY package*.json ./
RUN npm install

# Copiar el código del frontend
COPY . .

# Exponer el puerto del frontend
EXPOSE 9800

# Comando de inicio
CMD ["npm", "start"]