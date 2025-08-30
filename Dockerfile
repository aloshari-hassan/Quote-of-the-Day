# Dockerfile (Version 2)
# This file defines the steps to build a Docker image for our Flask API.

# 1. Start with an official Python runtime as a parent image.
FROM python:3.9-slim-bullseye

# 2. Set the working directory inside the container to /app.
WORKDIR /app

# 3. Copy the requirements file and install dependencies.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the application's source code.
# We no longer need to copy the 'templates' directory.
COPY app.py .

# 5. Expose port 5000.
EXPOSE 5000

# 6. Define the command to run the application.
CMD ["python", "app.py"]
