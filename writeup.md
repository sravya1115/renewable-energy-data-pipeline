# Solution Design Write-up

## Overview
I designed an event-driven AWS data pipeline for a mock renewable energy company. The solution ingests simulated live JSON data, processes each file in real time, identifies anomalies, and stores processed data for querying and analysis.

## Workflow
1. A Python simulator generates random renewable energy data for multiple sites.
2. The simulator uploads JSON files to Amazon S3 at regular intervals.
3. S3 triggers an AWS Lambda function whenever a new JSON file is uploaded.
4. Lambda reads the file, calculates net energy, detects anomalies, and stores the processed records in DynamoDB.
5. A FastAPI application provides endpoints to query data by site and time range and to fetch anomalies.
6. A Python visualization script reads the stored data and generates charts showing trends and anomaly distribution.

## Why this design
This design is simple, scalable, and aligned with real-world cloud data engineering patterns. S3 is ideal for raw file ingestion, Lambda supports serverless event-driven processing, and DynamoDB enables efficient querying by site and timestamp.

## Anomaly Detection
A record is flagged as an anomaly when:
- `energy_generated_kwh < 0`
- `energy_consumed_kwh < 0`

## Scalability Considerations
The design can support larger workloads because:
- S3 can handle large numbers of files
- Lambda can process multiple uploads automatically
- DynamoDB scales well for NoSQL workloads

## Challenges
The main challenges were:
- setting up IAM permissions correctly
- connecting local Python scripts to AWS
- ensuring the S3 bucket trigger invoked Lambda correctly

## Conclusion
The final solution meets the assignment requirements by delivering ingestion, processing, storage, querying, and visualization in a working AWS-based pipeline.