import os

from dotenv import load_dotenv
from pymongo import MongoClient, __version__ as PYMONGO_VERSION
from pymongo.errors import BulkWriteError, ConnectionFailure, PyMongoError
from pymongo.operations import SearchIndexModel


load_dotenv()


client = MongoClient(os.getenv("MONGO_URI"))
collection = client["vectorstore_db"]["profiles_5_vectorstore"]


def ping_mongodb(client: MongoClient=client) -> bool:
    """To check if successful connection to mongodb"""
    try:
        client.admin.command('ping')
        print("✅ Connected!")
    except Exception as e:
        print("❌ Connection failed:", e)


class MongoDBManager:
    def __init__(self, uri:str = os.getenv("MONGO_URI"), db_name: str="vectorstore_db", collection_name: str="profiles_5_vectorstore", timeout=5000):
        self.uri = uri
        self.db_name = db_name
        self.collection_name = collection_name
        self.timeout = timeout
        self.client = None
        self.collection = None

    def __enter__(self):
        try:
            # Connect to MongoDB
            self.client = MongoClient(self.uri, serverSelectionTimeoutMS=self.timeout)
            self.client.admin.command("ping")  # Test connection
            print("✅ Connected to MongoDB")

            # Select database and collection
            db = self.client[self.db_name]
            self.collection = db[self.collection_name]

            return self.collection

        except ConnectionFailure as cf:
            print("❌ Could not connect to MongoDB:", cf)
            raise  # Re-raise so the with-block doesn't execute

    def __exit__(self, exc_type, exc_value, exc_traceback):
        if self.client:
            self.client.close()
            print("🔌 Connection closed")

        # Optional: handle exceptions inside the with block
        if exc_type:
            print("❌ Exception occurred:", exc_value)

        # Return False to propagate exceptions
        return False


def vector_search(
    query_vector: list,
    filters: dict = None,
    limit: int = 5,
    num_candidates: int = 100,
    index_name: str = "profiles_vector_search_euclidean"
):
    if not isinstance(query_vector, list) or not query_vector:
        raise ValueError("query_vector must be a non-empty list of floats")

    pipeline = [
        {
            "$vectorSearch": {
                "index": index_name,
                "path": "embedding",
                "queryVector": query_vector,
                "numCandidates": num_candidates,
                "limit": limit,
                **({"filter": filters} if filters else {})
            }
        },
        {
            "$addFields": {
                "score": {"$meta": "vectorSearchScore"}
            }
        }
    ]

    try:
        with MongoDBManager() as collection:
            return list(collection.aggregate(pipeline))

    except PyMongoError as e:
        print("❌ MongoDB vector search error:")
        print("Pipeline:", pipeline)
        print("Error:", str(e))
        raise

    except Exception as e:
        print("❌ Unexpected error during vector search:", str(e))
        raise