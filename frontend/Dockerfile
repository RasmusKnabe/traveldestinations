FROM node:20-alpine AS builder
WORKDIR /app
RUN npm install -g typescript
COPY tsconfig.json .
COPY src/ ./src/
RUN tsc

FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html/dist
COPY index.html create.html edit.html login.html signup.html /usr/share/nginx/html/
COPY style.css /usr/share/nginx/html/
COPY nginx.conf /etc/nginx/conf.d/default.conf
