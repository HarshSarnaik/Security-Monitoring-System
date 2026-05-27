# AI Driven Security Monitoring System

An end-to-end event-driven security monitoring system built using Kafka, Celery, FastAPI, Redis and Docker.

## Features

- Real-time sensor event generation
- Kafka event streaming
- Celery asynchronous processing
- AI-based threat scoring
- Terminal dashboard with Rich
- FastAPI backend
- Dockerized architecture
- Email alert system
- KRaft Kafka deployment

## Architecture

Sensors
↓
Kafka
↓
Consumer
↓
Celery
↓
AI Threat Detection
↓
FastAPI
↓
Email Alerts

## Tech Stack

- Python
- FastAPI
- Kafka 4.3
- Redis
- Celery
- Docker
- Rich
- SMTP

## Run

```bash
docker compose up --build