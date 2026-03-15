# Renewable Energy Data Pipeline on AWS

## Project Overview
This project implements a scalable data engineering pipeline for a mock renewable energy company using AWS. The pipeline simulates a live stream of energy generation and consumption data, processes incoming JSON files in real time using AWS Lambda, stores processed results in DynamoDB, exposes APIs for querying data, and creates visualizations for insights.

## Architecture
Python Simulator → Amazon S3 → AWS Lambda → Amazon DynamoDB → FastAPI → Visualization with Python

## AWS Services Used
- Amazon S3 for raw JSON data storage
- AWS Lambda for real-time processing
- Amazon DynamoDB for processed data storage
- IAM for access control

## Features Implemented
- Simulated live data feed uploading JSON files to S3
- Automatic Lambda trigger on file upload
- Real-time processing of energy data
- Net energy calculation
- Anomaly detection for negative values
- Processed data storage in DynamoDB
- FastAPI endpoints for querying records and anomalies
- Python visualizations for trends and anomaly distribution

## Input Data Schema
Each JSON record contains:
- site_id
- timestamp
- energy_generated_kwh
- energy_consumed_kwh

## Processing Logic
For each record:
- net_energy_kwh = energy_generated_kwh - energy_consumed_kwh
- anomaly = true if energy_generated_kwh < 0 or energy_consumed_kwh < 0

## DynamoDB Schema
- Partition Key: site_id
- Sort Key: timestamp

## API Endpoints
### Health Check
`GET /health`

### Fetch Records for Site and Time Range
`GET /records?site_id=site_001&start=2026-03-15T00:00:00Z&end=2026-03-17T23:59:59Z`

### Fetch Anomalies for a Site
`GET /anomalies?site_id=site_001`

## Setup Instructions

### 1. Create AWS Resources
- Create S3 bucket
- Create DynamoDB table named `energy_processed_data`
- Create Lambda function named `process_energy_file`
- Add S3 trigger to Lambda
- Add IAM permissions for Lambda

### 2. Configure Local AWS Access
Install AWS CLI and run:
```bash
aws configure