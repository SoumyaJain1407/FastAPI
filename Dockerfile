FROM python:3.15.2

WORKDIR /FastAPI

COPY . /FastAPI

RUN pip install fastapi uvicorn prometheus-fastapi-instrumentator

CMD ["uvicorn", "main_prometheus:app", "--host", "0.0.0.0", "--port", "8000"]
