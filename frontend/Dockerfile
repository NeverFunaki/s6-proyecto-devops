# Nginx ligero basado en Alpine
FROM nginx:alpine

# Configuración de Nginx (proxy inverso hacia el servicio "api")
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Contenido estático de la interfaz
COPY src/ /usr/share/nginx/html/

EXPOSE 80
