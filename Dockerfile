# lightweight Python image
FROM python:3.10-slim

# Set working directory to your project root
WORKDIR /app/Distributed_Data_Watcher_Service

# Copy everything from your local project into the container
COPY . /app/Distributed_Data_Watcher_Service

# Install python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Create folders for file lifecycle (inbox, processed, error)
RUN mkdir -p inbox processed error

# Run the watcher service when the container starts
CMD ["python", "-m", "main"]