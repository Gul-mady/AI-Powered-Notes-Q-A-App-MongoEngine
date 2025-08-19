from mongoengine import connect, disconnect
from app.config.settings import settings

# connect to MongoDB using MongoEngine
try:
    # Disconnect any existing connections
    disconnect()
    
    # Connect to MongoDB using MongoEngine
    connect(
        db=settings.DB_NAME,
        host=settings.MONGO_URL,
        alias='default'
    )
    
    # print("MongoDB URL:", settings.MONGO_URL)  # debuging
    # print("Database Name:", settings.DB_NAME)  # debuging
    # print("Connected to MongoDB using MongoEngine") # debuging
except Exception as e:
    print("Failed to connect to MongoDB", e)
    
    
    