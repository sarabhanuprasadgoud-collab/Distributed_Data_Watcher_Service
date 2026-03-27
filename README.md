# Distributed Data Watcher Service

## 1. Overview

A lightweight, asynchronous Python service that monitors a landing zone (`./inbox`) for incoming telemetry JSON files, performs statistical analysis, and persists results. This simulates ingestion services commonly used in AI/Data platforms.

---

## 2. Functional Requirements

- **File Monitoring**: Watches `./inbox` for new `.json` files.
- **Data Processing**:
  - Extract sensor readings.
  - Calculate moving average of the `value` field.
  - Identify outliers (> 2 standard deviations from mean).
- **Persistence**: Save summary to SQLite (`filename`, `average_value`, `outlier_count`, `processed_at`).
- **Concurrency**: Non-blocking watcher using `asyncio`.
- **File Lifecycle**:
  - Success → move to `./processed`
  - Error → move to `./error`

---

## 3. Technical Constraints

- Python 3.10+
- Pydantic for validation
- SQLite for persistence
- Dockerfile included for environment setup
- Unit tests provided for calculation logic

---

## 4. Architectural Choices

• **Async I/O with asyncio**: Used to ensure non‑blocking file monitoring and concurrent processing. This way, large files don’t delay detection of new arrivals.

• **Schema validation with Pydantic**: Provides strict type checks and clear error handling for incoming JSON telemetry, making the service more robust against malformed data.

• **SQLite for persistence**: Chosen for simplicity and portability. It requires no external setup and is sufficient for lightweight ingestion workloads.

• **Containerization with Docker**: A Dockerfile is included to guarantee reproducible environments and simplify deployment across local machines, CI/CD pipelines, and cloud platforms.

• **Future scalability**: The design balances simplicity with scalability. It can easily evolve toward PostgreSQL or cloud‑native services such as Amazon Relational Database Service (Amazon RDS), Amazon Elastic Container Service (Amazon ECS), and AWS Fargate when higher throughput is required.

## 5. Setup

### Virtualenv
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m main
```
---

## 6. Testing

Run unit tests:
```bash
pytest app/tests/
```
---

## 7. Sample Data

Example (sensor_data.json):
```Json
[
  {"id": 1, "value": 25.4, "timestamp": "2026-03-17T10:00:00Z"},
  {"id": 2, "value": 26.1, "timestamp": "2026-03-17T10:01:00Z"},
  {"id": 3, "value": 24.8, "timestamp": "2026-03-17T10:02:00Z"},
  {"id": 4, "value": 85.0, "timestamp": "2026-03-17T10:03:00Z"}
]
```
---

## 8. Scaling Strategy (10,000 files/minute)

• **File ingestion**: Instead of watching a local folder, I would move incoming files to Amazon Simple Storage Service (Amazon S3), which is designed for massive parallel uploads and reliable storage.

• **Event queue**: Configure Amazon S3 events to push notifications into Amazon Simple Queue Service (Amazon SQS) or Apache Kafka, so multiple worker containers can consume jobs concurrently without conflicts.

• **Horizontal scaling**: Run the watcher service as Docker containers in Amazon Elastic Container Service (Amazon ECS) with AWS Fargate (serverless container execution). This makes it easy to scale out tasks when load increases.

• **Database**: Replace SQLite with Amazon Relational Database Service (Amazon RDS) using PostgreSQL, which supports concurrent writes, read replicas, and higher throughput.

• **Monitoring & auto‑scaling**: Use Amazon CloudWatch to track CPU, memory, and queue depth, and configure auto‑scaling policies to adjust container count automatically.

• **Batching**: Optimize processing by handling files in small batches rather than one‑by‑one, reducing overhead and improving throughput.

---

## 8. Submission Criteria

• Code runnable via Docker or virtualenv.

• Public GitHub repository with Dockerfile, requirements.txt, README.md, and tests.

• README includes architectural choices and scaling strategy.

---

## Docker

```bash
docker build -t watcher-service .
docker run -v $(pwd)/Distributed_Data_Watcher_Service/inbox:/app/Distributed_Data_Watcher_Service/inbox watcher-service
```
---

## Docker Compose (Optional)

• Start the Service.
```bash
docker-compose up --build
```
• Scale Horizontally (run multiple watcher containers).
```bash
docker-compose up --scale watcher=3
```
---

## AWS Deployment Notes

• Push Docker image to Amazon ECR.

• Deploy on Amazon ECS with Fargate.

• Use Amazon RDS for persistence.

• Store files in Amazon S3 instead of local inbox.

• Configure CloudWatch for monitoring and scaling.

• Set alarms and auto‑scaling rules.

---
### Author
Sara Bhanu Prasad Goud
[LinkedIn](https://www.linkedin.com/in/sara-bhanu-prasad-goud-94a96011a)
