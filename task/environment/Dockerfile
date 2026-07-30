FROM python:3.10-slim

# Install system dependencies if needed
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install python packages required for the ML task
RUN pip install --no-cache-dir pandas scikit-learn

WORKDIR /app