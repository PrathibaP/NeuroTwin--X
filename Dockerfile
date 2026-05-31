FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
RUN pip install --no-cache-dir -e ".[api]"

COPY configs ./configs
EXPOSE 8000
CMD ["uvicorn", "neurotwinx.api:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000"]

