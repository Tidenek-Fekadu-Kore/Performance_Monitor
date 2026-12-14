import json
import os
from datetime import datetime
from pymongo import MongoClient
from config import host, user, password, authSource, TARGET_DATABASE, JSON_FILES_FOLDER

# -----------------------------
# Load JSON file (supports JSON array or JSON Lines)
# -----------------------------
def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read().strip()
        if text.startswith("["):  # Standard JSON array
            return json.loads(text)
        else:  # JSON Lines
            data = []
            for line in text.splitlines():
                line = line.strip()
                if line:
                    data.append(json.loads(line))
            return data

# -----------------------------
# Detect ISO 8601 timestamps and convert to datetime
# -----------------------------
def convert_timestamp(value):
    if not isinstance(value, str):
        return value
    if "T" in value and ":" in value:
        try:
            val = value.replace("Z", "+00:00")  # handle UTC 'Z'
            return datetime.fromisoformat(val)
        except:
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
# Main import function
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
    print(f"Connected. Using database: {TARGET_DATABASE}")

    # -----------------------------
    # Collect all JSON files
    # -----------------------------
    data_files = []
    if os.path.exists(JSON_FILES_FOLDER):
        data_files = [
            os.path.join(JSON_FILES_FOLDER, f)
            for f in os.listdir(JSON_FILES_FOLDER)
            if f.endswith(".json")
        ]
        print(f"Found {len(data_files)} JSON files in {JSON_FILES_FOLDER}")
    else:
        print(f"WARNING: Folder not found → {JSON_FILES_FOLDER}")

    # -----------------------------
    # Load & convert JSON
    # -----------------------------
    data_list = []
    for f in data_files:
        content = load_json(f)
        if isinstance(content, list):
            for item in content:
                data_list.append(convert_document(item))
        else:
            data_list.append(convert_document(content))
        print(f"Loaded file: {os.path.basename(f)}")

    # -----------------------------
    # Insert into MongoDB
    # -----------------------------
    db["main_data"].delete_many({})
    if data_list:
        db["main_data"].insert_many(data_list)

    print("\n✔ Import complete!")
    print(f"  - Inserted {len(data_list)} documents into 'main_data'")

    client.close()
    print("\nMongoDB connection closed.\n")

# -----------------------------
# Run the script
# -----------------------------
if __name__ == "__main__":
    main()
