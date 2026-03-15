from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

db_client = None
db = None

def init_db(app):
    global db_client, db
    try:
        mongo_uri = app.config['MONGO_URI']
        db_client = MongoClient(mongo_uri)
        
        # Verify connection
        db_client.admin.command('ping')
        print("Successfully connected to MongoDB.")
        
        # Extract database name from URI, default to 'CURA_ai_db' 
        db_name = 'CURA_ai_db'
        if 'mongodb://' in mongo_uri or 'mongodb+srv://' in mongo_uri:
             uri_parts = mongo_uri.split('/')
             if len(uri_parts) > 3:
                 parsed_db_name = uri_parts[-1].split('?')[0]
                 if parsed_db_name:
                     db_name = parsed_db_name
        
        db = db_client[db_name]
        return db
    except ConnectionFailure as e:
        print(f"Failed to connect to MongoDB: {e}")
        return None

def get_db():
    if db is None:
        raise Exception("Database not initialized. Call init_db first.")
    return db

