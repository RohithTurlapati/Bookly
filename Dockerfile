FROM python:3.11-slim

WORKDIR /bookly

COPY req.txt .

RUN pip install --no-cache-dir -r req.txt

COPY src/ ./src

EXPOSE 8000

CMD ["uvicorn", "src:app", "--host", "0.0.0.0", "--port", "8000"]