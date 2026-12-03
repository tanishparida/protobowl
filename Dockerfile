FROM node:18-bookworm-slim
WORKDIR /app

COPY package.json package-lock.json ./
RUN npm ci --omit=dev --no-audit --no-fund

COPY tools/package.json tools/package-lock.json ./tools/
RUN npm ci --prefix tools --omit=dev --no-audit --no-fund

COPY . .
ENV NODE_ENV=production
ENV PORT=8080
EXPOSE 8080
CMD ["npm", "start"]
