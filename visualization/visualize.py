import boto3
import pandas as pd
import matplotlib.pyplot as plt
from decimal import Decimal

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


response = table.scan()
items = convert_decimal(response.get("Items", []))

df = pd.DataFrame(items)

if df.empty:
    print("No data found in DynamoDB")
    exit()

df["timestamp"] = pd.to_datetime(df["timestamp"])

# 1. Generation vs Consumption per site
for site in df["site_id"].unique():
    site_df = df[df["site_id"] == site].sort_values("timestamp")

    plt.figure(figsize=(10, 5))
    plt.plot(site_df["timestamp"], site_df["energy_generated_kwh"], label="Generated")
    plt.plot(site_df["timestamp"], site_df["energy_consumed_kwh"], label="Consumed")
    plt.title(f"Energy Generation vs Consumption - {site}")
    plt.xlabel("Time")
    plt.ylabel("kWh")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{site}_generation_vs_consumption.png")
    plt.close()

# 2. Anomaly count by site
anomaly_counts = df[df["anomaly"] == True]["site_id"].value_counts()

plt.figure(figsize=(8, 5))
anomaly_counts.plot(kind="bar")
plt.title("Anomalies by Site")
plt.xlabel("Site ID")
plt.ylabel("Anomaly Count")
plt.tight_layout()
plt.savefig("anomalies_by_site.png")
plt.close()

# 3. Net energy trend over time
trend_df = df.sort_values("timestamp")

plt.figure(figsize=(10, 5))
plt.plot(trend_df["timestamp"], trend_df["net_energy_kwh"])
plt.title("Net Energy Trend Over Time")
plt.xlabel("Time")
plt.ylabel("Net Energy (kWh)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("net_energy_trend.png")
plt.close()

print("Charts created successfully")