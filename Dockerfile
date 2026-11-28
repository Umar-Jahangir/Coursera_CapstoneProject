FROM node:22-bookworm-slim AS ui
WORKDIR /src
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY frontend/ ./
RUN npm run build

FROM python:3.11-slim-bookworm
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY requirements*.txt ./
RUN pip install --no-cache-dir -r requirements-postgres.txt \
    && mkdir -p /data && chown 10001:10001 /data
COPY backend/ ./backend/
COPY --from=ui /src/dist/ ./frontend/dist/
USER 10001:10001
EXPOSE 8080
CMD ["uvicorn", "backend.account:app_factory", "--factory", "--host", "0.0.0.0", "--port", "8080"]
