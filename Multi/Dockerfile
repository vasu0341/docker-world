#this is base image

FROM ubuntu as Build

WORKDIR /app

RUN apt-get update && apt-get install -y  python3

COPY python.py .

#this run time

FROM python:3.11-slim

COPY --from=Build /app/python.py .

CMD ["python", "python.py"]
