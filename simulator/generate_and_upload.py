import json
import random
import time
from datetime import datetime, timezone
import boto3

BUCKET_NAME = "sravya-energy-raw-data-2026-138094353641-us-east-2-an"   # replace if your bucket name is different
SITE_IDS = ["site_001", "site_002", "site_003", "site_004", "site_005"]

s3 = boto3.client("s3", region_name="us-east-2")

def generate_record(site_id):
    generated = round(random.uniform(50, 200), 2)
    consumed = round(random.uniform(30, 180), 2)

    # 10% chance to create an anomaly
    if random.random() < 0.1:
        if random.choice([True, False]):
            generated = round(random.uniform(-50, -1), 2)
        else:
            consumed = round(random.uniform(-50, -1), 2)

    return {
        "site_id": site_id,
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "energy_generated_kwh": generated,
        "energy_consumed_kwh": consumed
    }

def generate_batch():
    return [generate_record(site_id) for site_id in SITE_IDS]

def upload_json_to_s3(data):
    file_time = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")
    file_name = f"energy_data_{file_time}.json"

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=file_name,
        Body=json.dumps(data, indent=2),
        ContentType="application/json"
    )

    print(f"Uploaded {file_name}")

if __name__ == "__main__":
    while True:
        batch = generate_batch()
        upload_json_to_s3(batch)

        print("Sleeping for 30 seconds...")
        time.sleep(30)   # 5 minutes