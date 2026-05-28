# AI-Driven Security Monitoring System

An end-to-end real-time security monitoring system built using Kafka, FastAPI, Celery, Redis, Docker, and AI-based threat analysis.

This project simulates a smart security environment with multiple sensors generating events continuously. Events are streamed using Kafka, processed asynchronously through Celery workers, analyzed using an AI-based threat scoring mechanism, displayed in a terminal dashboard, exposed through FastAPI APIs, and can automatically send email alerts to the owner during dangerous events.

---

## Features

### Real-time Sensor Simulation

The system continuously simulates 5 different security sensors:

- Motion Sensor
- Temperature Sensor
- Door Sensor
- Smoke Sensor
- Camera Trigger Sensor

---

### Event Streaming using Kafka

Sensor events are streamed using:

- Apache Kafka 4.3
- KRaft mode (No ZooKeeper)

Provides:

- Event-driven architecture
- Decoupled communication
- Scalable data flow

---

### Asynchronous Processing using Celery

Incoming Kafka events are:

- Consumed by Kafka Consumer
- Sent to Celery workers
- Processed asynchronously

Benefits:

- Non-blocking processing
- Better scalability
- Task queue management

---

### AI-based Threat Detection

The AI service evaluates incoming events and assigns:

- Threat score
- Threat level

Threat categories:

| Score | Status |
|---------|----------|
| 0–30 | SAFE |
| 31–70 | WARNING |
| >70 | DANGER |

Examples:

| Event | Score | Result |
|---------|---------|---------|
| Door forced | 90 | DANGER |
| Unknown person detected | 80 | DANGER |
| Smoke >60 | 100 | DANGER |
| Motion >70 | 50 | WARNING |

---

### Terminal Dashboard

Uses Rich library for a real-time dashboard:

Example:

```text
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Security Monitor             ┃
┣━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━┫
┃ Sensor   ┃ Value   ┃ Status  ┃
┣━━━━━━━━━━╋━━━━━━━━━╋━━━━━━━━━┫
┃ camera   ┃ unknown ┃ DANGER  ┃
┗━━━━━━━━━━┻━━━━━━━━━┻━━━━━━━━━┛
```

---

### Automatic Email Alerts

Dangerous threats automatically trigger email notifications to the owner.

Example email:

```text
Subject:
🚨 Security Alert: DANGER

Body:

Security Alert Triggered

Sensor: Door
Value: forced
Threat Score: 90
Status: DANGER

Please investigate immediately.
```

---

### FastAPI Backend

Available APIs:

| Endpoint | Description |
|------------|-------------|
| / | Project status |
| /health | Health check |
| /alerts | View alert history |
| /docs | Swagger documentation |

Swagger:

```text
http://localhost:8000/docs
```

---

### Dockerized Architecture

Entire project runs inside Docker containers:

- Kafka
- Redis
- FastAPI
- Celery
- Producer
- Consumer

Benefits:

- Easy deployment
- Reproducible environment
- Portable setup

---

# Architecture

```text
                    +----------------+
                    | 5 Sensors      |
                    |----------------|
                    | Motion         |
                    | Temperature    |
                    | Door           |
                    | Smoke          |
                    | Camera         |
                    +--------+-------+
                             |
                             |
                             v

                    +----------------+
                    | Producer       |
                    +--------+-------+
                             |
                             |
                             v

                    +----------------+
                    | Kafka Broker   |
                    | (KRaft Mode)   |
                    +--------+-------+
                             |
                             |
                             v

                    +----------------+
                    | Consumer       |
                    +--------+-------+
                             |
                             |
                             v

                    +----------------+
                    | Celery Worker  |
                    +--------+-------+
                             |
                             |
                             v

                    +----------------+
                    | AI Analysis    |
                    +--------+-------+
                             |
            +----------------+---------------+
            |                                |
            |                                |
            v                                v

+---------------------+       +---------------------+
| Terminal Dashboard  |       | Email Alerts        |
+---------------------+       +---------------------+

                             |
                             |
                             v

                    +----------------+
                    | FastAPI APIs   |
                    +----------------+
```

---

# Project Structure

```text
security-system/
│
├── app.py
├── ai_service.py
├── producer.py
├── consumer.py
├── email_service.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── data/
│   └── alerts.json
│
└── screenshots/
```

---

# Tech Stack

### Backend

- Python
- FastAPI

### Event Streaming

- Apache Kafka 4.3
- KRaft

### Task Queue

- Celery
- Redis

### Monitoring

- Rich Terminal Dashboard

### Notifications

- SMTP Email Service

### Containerization

- Docker
- Docker Compose

---

# Installation

Clone repository:

```bash
git clone https://github.com/HarshSarnaik/Security-Monitoring-System.git

cd Security-Monitoring-System
```

---

## Configure Environment Variables

Create:

```bash
.env
```

Add:

```env
EMAIL=your_email@gmail.com
PASSWORD=your_google_app_password
OWNER_EMAIL=owner_email@gmail.com
```

Do not use your normal Gmail password.

Use a Google App Password.

---

## Run Project

Build containers:

```bash
docker compose build
```

Run:

```bash
docker compose up
```

Run in background:

```bash
docker compose up -d
```

---

# View Running Containers

```bash
docker ps
```

---

# Access API Documentation

Swagger UI:

```text
http://localhost:8000/docs
```

Health API:

```text
http://localhost:8000/health
```

Alerts API:

```text
http://localhost:8000/alerts
```

---

# Future Improvements

- Database support (PostgreSQL)
- Live dashboard using WebSockets
- SMS notifications
- Telegram bot integration
- OpenCV camera processing
- JWT authentication
- Grafana monitoring
- Prometheus metrics
- ML-based anomaly detection

---

# Author

Harsh Sharadrao Sarnaik

GitHub:

https://github.com/HarshSarnaik

---

If you found this project useful, consider giving it a star.
