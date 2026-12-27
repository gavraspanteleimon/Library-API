# Start from a small Linux that already has Python
FROM python:3.14-slim

# Show prints and logs immediately
ENV PYTHONUNBUFFERED=1

# Work inside this folder of the box
WORKDIR /app

# Copy only the list of packages first
COPY requirements.txt .

# Install the packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of our code (from here, to there)
COPY . .

# Start Gunicorn on port 8000
CMD ["gunicorn", "library_service.wsgi:application", "--bind", "0.0.0.0:8000"]