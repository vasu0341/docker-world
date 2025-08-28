# Use official Python base image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy the script into container
COPY app.py .

# Run the script when container starts
CMD ["python", "app.py"]

