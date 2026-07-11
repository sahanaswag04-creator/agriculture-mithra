# ── Base ──────────────────────────────────────────────────────────────────────
FROM python:3.11-slim

LABEL maintainer="Agriculture Mithra Team"
LABEL description="AI-powered crop recommendation & farm advisory platform"

# ── System deps ────────────────────────────────────────────────────────────────
RUN apt-get update && apt-get install -y --no-install-recommends \
        build-essential \
        curl \
        git \
    && rm -rf /var/lib/apt/lists/*

# ── Working directory ──────────────────────────────────────────────────────────
WORKDIR /app

# ── Python dependencies (cached layer) ────────────────────────────────────────
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# ── Copy source code ───────────────────────────────────────────────────────────
COPY . .

# ── Create required directories ────────────────────────────────────────────────
RUN mkdir -p data/raw data/processed data/external models logs

# ── Environment defaults (override at runtime) ─────────────────────────────────
ENV OPENWEATHER_API_KEY=""
ENV AGMARKNET_API_KEY=""
ENV API_BASE_URL="http://localhost:8000"
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

# ── Expose ports ───────────────────────────────────────────────────────────────
EXPOSE 8000   
EXPOSE 8501   

# ── Health check ───────────────────────────────────────────────────────────────
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# ── Entrypoint: run both API and Streamlit via supervisord ────────────────────
# For production, use docker-compose to run them separately.
# For a single-container demo:
COPY docker/supervisord.conf /etc/supervisord.conf

RUN pip install --no-cache-dir supervisor

CMD ["supervisord", "-c", "/etc/supervisord.conf"]
