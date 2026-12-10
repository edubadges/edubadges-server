# Use the official Python image from the Docker Hub
FROM python:3.12

# Install system dependencies for cairo
RUN apt-get update && apt-get install -y \
    libcairo2-dev \
    && rm -rf /var/lib/apt/lists/*

# Set the working directory in the container
WORKDIR /app

# Copy the dependencies into the container
COPY requirements.txt requirements-dev.txt ./

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt -r requirements-dev.txt

# Set the entrypoint script
ENTRYPOINT ["./docker/entrypoint.sh"]
