import json
from pymongo import MongoClient
import logging

def connect_to_database(dbname, user, password, host, port,authSource):
    """Connect to MongoDB and return database reference."""
    try:
        client = MongoClient(
            host=host,
            port=port,
            username=user,
            password=password,
            authSource=authSource
        )
        db = client[dbname]
        return db,client
    except Exception as e:
        logging.error(f"Error connecting to MongoDB: {e}")
        return None


def read_queries_from_file(file_path):
    """Read JSON queries from a file."""
    try:
        with open(file_path, "r") as f:
            return json.load(f)
    except Exception as e:
        print(f"Error reading query file: {e}")
        return []


def execute_queries(db, queries):
    """Execute queries loaded from JSON."""
    results = []

    for q in queries:
        if "collection" not in q:
            raise Exception("Query must contain 'collection'.")

        collection = db[q["collection"]]

        if "find" in q:
            output = list(collection.find(q.get("find", {}), q.get("project", {})))

        elif "aggregate" in q:
            output = list(collection.aggregate(q["aggregate"]))
        elif "distinct" in q:
            # Use the distinct key on the collection
            field_name = q["distinct"]
            output = collection.distinct(field_name)

        else:
            raise Exception("Query must contain 'find','aggregate' , or 'distinct'.")

        results.append({
            "name": q.get("name", "Unnamed Query"),
            "result": output
        })

    return results
