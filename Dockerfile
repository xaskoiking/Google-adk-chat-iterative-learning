# Use the official Python image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install flask gunicorn

# Copy the application code
COPY . .

# Expose the port Cloud Run expects
EXPOSE 8080

# Use gunicorn to serve the Flask app - REPLACED BY ADK WEB
# CMD ["gunicorn", "--bind", "0.0.0.0:8080", "server:app"]

# Start the ADK Web UI server
CMD ["adk", "web", ".", "--host", "0.0.0.0", "--port", "8080"]
