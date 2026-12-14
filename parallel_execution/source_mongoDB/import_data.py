import os
import json
from pymongo import MongoClient
import ijson  # for streaming large JSON arrays
from dateutil import parser  # robust ISO 8601 parsing
from config import host, user, password, authSource, TARGET_DATABASE, JSON_FILES_FOLDER

# -----------------------------
# Convert ISO 8601 timestamps to datetime
# -----------------------------
def convert_timestamp(value):
    if isinstance(value, str):
        try:
            return parser.isoparse(value)  # handles Z and offset times
        except Exception:
            return value
    return value

# -----------------------------
# Recursively convert timestamps in documents
# -----------------------------
def convert_document(doc):
    if isinstance(doc, dict):
        return {k: convert_document(v) for k, v in doc.items()}
    elif isinstance(doc, list):
        return [convert_document(i) for i in doc]
    else:
        return convert_timestamp(doc)

# -----------------------------
# Import a single JSON file safely
# -----------------------------
def import_json_file(file_path, collection, batch_size=1000):
    print(f"\nImporting file: {os.path.basename(file_path)}")
    inserted_count = 0

    try:
        with open(file_path, "r", encoding="utf-8-sig") as f:
            first_char = f.read(1)
            f.seek(0)

            # Detect JSON array vs newline-delimited JSON
            if first_char == "[":
                objects = ijson.items(f, "item")
            else:
                objects = (json.loads(line) for line in f if line.strip())

            batch = []
            for obj in objects:
                try:
                    obj = convert_document(obj)
                    batch.append(obj)
                except Exception as e:
                    print(f"Skipping document due to conversion error: {e} → {obj}")
                    continue

                if len(batch) >= batch_size:
                    try:
                        collection.insert_many(batch, ordered=False)
                        inserted_count += len(batch)
                        print(f"Inserted {inserted_count} documents...", end="\r")
                    except Exception as e:
                        print(f"\nError inserting batch: {e}")
                    batch = []

            # Insert any remaining documents
            if batch:
                try:
                    collection.insert_many(batch, ordered=False)
                    inserted_count += len(batch)
                    print(f"Inserted {inserted_count} documents.", end="\r")
                except Exception as e:
                    print(f"\nError inserting final batch: {e}")

    except Exception as e:
        print(f"Error reading file {file_path}: {e}")

    print(f"\nFinished importing {os.path.basename(file_path)}, total inserted: {inserted_count}")

# -----------------------------
# Main function
# -----------------------------
def main():
    print("\nConnecting to MongoDB...")
    client = MongoClient(
        host,
        username=user,
        password=password,
        authSource=authSource
    )
    db = client[TARGET_DATABASE]
    collection = db["main_data"]
    print(f"Connected. Using database: {TARGET_DATABASE}")

    # Optional: clear existing documents for a full refresh
    collection.delete_many({})
    print("Cleared existing documents in 'main_data'.")

    # Get all JSON files
    if not os.path.exists(JSON_FILES_FOLDER):
        print(f"Folder not found → {JSON_FILES_FOLDER}")
        return

    data_files = [
        os.path.join(JSON_FILES_FOLDER, f)
        for f in os.listdir(JSON_FILES_FOLDER)
        if f.endswith(".json")
    ]
    print(f"Found {len(data_files)} JSON files in {JSON_FILES_FOLDER}")

    # Import each file
    total_inserted = 0
    for file_path in data_files:
        import_json_file(file_path, collection)
        total_inserted = collection.count_documents({})
        print(f"Total documents in collection so far: {total_inserted}")

    print(f"\n All files imported successfully. Total documents: {total_inserted}")
    client.close()
    print("MongoDB connection closed.\n")

# -----------------------------
# Run the script
# -----------------------------
if __name__ == "__main__":
    main()
