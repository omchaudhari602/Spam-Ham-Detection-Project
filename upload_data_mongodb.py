import pandas as pd
from pymongo import MongoClient
from dotenv import load_dotenv
import os

# load .env
load_dotenv()

# DEBUG: check if env is loading
uri = os.getenv("MONGO_URI")
print("Mongo URI:", uri)

if uri is None:
    raise Exception("MONGO_URI not loaded from .env")

client = MongoClient(uri)

db = client["spamdb"]
collection = db["emails"]
