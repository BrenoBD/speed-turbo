FROM nginx:1.27-alpine

# Config
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Conteúdo do site
COPY *.html /usr/share/nginx/html/
COPY robots.txt sitemap.xml /usr/share/nginx/html/
COPY assets/ /usr/share/nginx/html/assets/

EXPOSE 80
