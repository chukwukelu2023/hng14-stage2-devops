# ---------- BUILD STAGE ----------
FROM node:18-alpine AS base

WORKDIR /app

RUN addgroup -S appgroup && adduser -S appuser -G appgroup

COPY package*.json ./
RUN npm install

COPY . .

# ---------- SECURITY ----------
USER appuser

# ---------- HEALTHCHECK ----------
HEALTHCHECK CMD wget -qO- http://localhost:3000/health || exit 1

# ---------- RUN ----------
CMD ["node", "app.js"]
