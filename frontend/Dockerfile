FROM node:20-alpine AS builder

WORKDIR /app
COPY package.json ./
RUN npm install --silent
COPY . .

ARG REACT_APP_WS_URL=ws://localhost:8000/api/v1/stream
ARG REACT_APP_API_URL=http://localhost:8000/api/v1
ENV REACT_APP_WS_URL=$REACT_APP_WS_URL
ENV REACT_APP_API_URL=$REACT_APP_API_URL

RUN npm run build

FROM nginx:1.25-alpine
COPY --from=builder /app/build /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 3000
CMD ["nginx", "-g", "daemon off;"]
