import os

# MongoDB connection settings
host = "mongodb://localhost:27017"
user = "--"
password = "---"
authSource = "admin"

# Target MongoDB database
TARGET_DATABASE = "CEBA_DATA_2_5GB"

# Base directory (parent folder)
BASE_DIR = r"path\parallel_execution\source_mongoDB\CEBA_Data_mongoDB"

# Folder containing JSON files
JSON_FILES_FOLDER = os.path.join(BASE_DIR, "Montoldre_JSON_files")