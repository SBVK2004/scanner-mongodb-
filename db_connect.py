from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

class MongoDB:
    def __init__(self):
        """
        Initializes the MongoDB client and connects to the specified database.
        It uses a MONGO_URI environment variable for secure connection.
        """
        try:
            mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
            self.client = MongoClient(mongo_uri)
            self.db = self.client["voltsec_scanner_db"]
            self.scanned_code_collection = self.db["scanned_code"]
            print("Successfully connected to MongoDB!")
        except Exception as e:
            print(f"Error connecting to MongoDB: {e}")
            self.client = None
            
    def insert_validated_code(self, code_data):
        """
        Inserts a single document (validated code data) into the 'scanned_code' collection.
        This function is called after a false positive check has been performed.
        """
        if self.client and code_data:
            return self.scanned_code_collection.insert_one(code_data)
        return None

    def close(self):
        """
        Closes the MongoDB connection.
        """
        if self.client:
            self.client.close()
            print("MongoDB connection closed.")