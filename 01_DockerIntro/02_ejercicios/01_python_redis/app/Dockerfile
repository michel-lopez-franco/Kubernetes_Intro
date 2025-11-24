FROM python:3.10-alpine

WORKDIR /usr/src/app

COPY . .

RUN pip install redis

CMD ["python", "main.py"]
