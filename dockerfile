FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /src

RUN apt-get update -y && \
    apt-get upgrade -y && \
    apt-get install curl -y 

RUN pip install --upgrade pip
RUN pip install poetry

COPY pyproject.toml poetry.lock ./

RUN poetry config virtualenvs.create false
RUN poetry install --no-root --no-interaction --no-ansi

COPY alembic.ini ./
COPY migrations ./migrations
COPY /app ./app

EXPOSE 8000

