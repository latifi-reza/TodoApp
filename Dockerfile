FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

RUN useradd -m myuser

COPY --chown=myuser:myuser ./core /app

USER myuser

CMD ["gunicorn", "core.wsgi:application", "--bind", "0.0.0.0:8000"]
