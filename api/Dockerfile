# ---------- BUILD STAGE ----------
FROM python:3.11-slim AS base

WORKDIR /app

# Create non-root user
RUN useradd -m appuser

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app
COPY . .

# ---------- SECURITY ----------
USER appuser

# ---------- HEALTHCHECK ----------
HEALTHCHECK CMD curl -f http://localhost:8000/health || exit 1

# ---------- RUN ----------
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
