from fastapi import FastAPI
import boto3
from boto3.dynamodb.conditions import Key
from decimal import Decimal

app = FastAPI()

dynamodb = boto3.resource("dynamodb", region_name="us-east-2")
table = dynamodb.Table("energy_processed_data")


def convert_decimal(obj):
    if isinstance(obj, list):
        return [convert_decimal(i) for i in obj]
    if isinstance(obj, dict):
        return {k: convert_decimal(v) for k, v in obj.items()}
    if isinstance(obj, Decimal):
        return float(obj)
    return obj


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/records")
def get_records(site_id: str, start: str, end: str):
    response = table.query(
        KeyConditionExpression=Key("site_id").eq(site_id) & Key("timestamp").between(start, end)
    )
    return convert_decimal(response.get("Items", []))


@app.get("/anomalies")
def get_anomalies(site_id: str):
    response = table.query(
        KeyConditionExpression=Key("site_id").eq(site_id)
    )
    items = convert_decimal(response.get("Items", []))
    anomalies = [item for item in items if item.get("anomaly") is True]
    return anomalies