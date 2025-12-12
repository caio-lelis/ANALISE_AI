# Stage 1: Build com Node/Vite
FROM node:20-alpine AS build
WORKDIR /app

# Copia dependências e config
COPY package.json package-lock.json* vite.config.js ./
COPY src ./src
COPY index.html ./
COPY .env ./

# Instala e gera build
RUN npm install
RUN npm run build

# Stage 2: Servir com Nginx
FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
