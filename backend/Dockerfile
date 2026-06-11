FROM python:3.11-slim

WORKDIR /app

# Copia o requirements que está dentro de backend
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 7000

# Como o FastAPI geralmente é iniciado pelo main.py, o comando abaixo assume
# que dentro de main.py você importou as rotas do controller.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "7000", "--reload"]