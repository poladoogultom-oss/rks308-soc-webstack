FROM python:3.12-slim
RUN useradd -m appuser
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
copy app.py .
USER appuser
CMD ["gunicorn", "-b", "0.0.0.0:8000", "-w", "2", "app:app"]
