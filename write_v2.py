import csv
import fastavro

schema = {
    "type": "record",
    "name": "Transaction",
    "fields": [
        {"name": "id",           "type": "int"},
        {"name": "event_time",   "type": "string"},
        {"name": "user_email",   "type": ["null", "string"], "default": None},
        {"name": "total_amount", "type": "float"},
        {"name": "currency",     "type": "string"}
    ]
}

parsed_schema = fastavro.parse_schema(schema)

records = []
with open("transactions_v2.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        records.append({
            "id":           int(row["id"]),
            "event_time":   row["event_time"],
            "user_email":   None,
            "total_amount": float(row["total_amount"]),
            "currency":     row["currency"]
        })

with open("transactions_v2.avro", "wb") as out:
    fastavro.writer(out, parsed_schema, records)

print("Written transactions_v2.avro")