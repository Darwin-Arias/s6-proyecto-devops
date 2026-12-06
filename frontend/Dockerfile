# Imagen del frontend: Nginx liviano con la página estática
FROM nginx:alpine
COPY src/ /usr/share/nginx/html/
# La configuración de Nginx se monta desde ./config (ver docker-compose.yml)
EXPOSE 80
