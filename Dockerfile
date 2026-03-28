FROM python:3.14-alpine3.23

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN pip install --upgrade pip
COPY ./requirements.docker.txt .
RUN pip install --upgrade -r requirements.docker.txt

COPY . .
