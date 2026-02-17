import csv
import fastavro

schema = {
    "type": "record",
    "name": "Transaction",
    "fields": [
        {"name": "id",           "type": "int"},
        {"name": "event_time",   "type": "string"},
        {"name": "user_email",   "type": "string"},
        {"name": "total_amount", "type": "float", "aliases": ["amount"]}
    ]
}

parsed_schema = fastavro.parse_schema(schema)

records = []
with open("transactions_v1.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        records.append({
            "id":           int(row["id"]),
            "event_time":   row["event_time"],
            "user_email":   row["user_email"],
            "total_amount": float(row["amount"])
        })

with open("transactions_v1.avro", "wb") as out:
    fastavro.writer(out, parsed_schema, records)

print("Written transactions_v1.avro")