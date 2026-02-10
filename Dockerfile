FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Set environment variables
ENV PYTHONUNBUFFERED=1

# Expose port for ADK Web UI
EXPOSE 8000

# Run the ADK Web server pointing to the package directory
CMD ["adk", "web", "tw_reservoir", "--port", "8000", "--host", "0.0.0.0"]
