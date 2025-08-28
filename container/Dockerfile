# -------- Builder Stage --------
FROM ubuntu:22.04 AS builder

WORKDIR /app

# Install Python
RUN apt-get update && apt-get install -y python3 python3-pip

# Copy app
COPY pppp.py .

# -------- Final Stage --------
FROM python:3.11-slim

WORKDIR /app

# Copy app from builder
COPY --from=builder /app/pppp.py .

# Create directory for logs
RUN mkdir -p /app/data

# Mount point for volume
VOLUME /app/data

# Run the app
CMD ["python", "pppp.py"]

