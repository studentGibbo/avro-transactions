import sys
import fastavro

def read_transactions(filepath: str):
    with open(filepath, "rb") as f:
        reader = fastavro.reader(f)
        for record in reader:
            print(
                f"id={record['id']} | "
                f"event_time={record['event_time']} | "
                f"total_amount={record.get('total_amount')} | "
                f"user_email={record.get('user_email')} | "
                f"currency={record.get('currency')}"
            )

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: uv run read_avro.py <file.avro>")
        sys.exit(1)
    read_transactions(sys.argv[1])
