#this is the base image

FROM ubuntu as Builder

WORKDIR /app

COPY python.py .

RUN apt-get update && apt-get install -y python3



#this is final stage

FROM python:3.11-slim

COPY --from=Builder /app/python.py .

CMD ["python3", "python.py"]


