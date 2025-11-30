from motor.motor_asyncio import AsyncIOMotorClient

MONGODB_URL = "mongodb://admin:admin123@161.132.41.237:27017/"
client = AsyncIOMotorClient(MONGODB_URL)
db = client.PlantDoctor
