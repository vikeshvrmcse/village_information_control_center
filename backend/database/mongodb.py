from motor.motor_asyncio import AsyncIOMotorClient
from core.config import MONGO_URI

client = AsyncIOMotorClient(MONGO_URI)
db = client["village_info_center"]
users_collection = db["users"]
villager_profiles_collection = db["villager_profiles"]
land_records_collection = db["land_records"]
complaints_collection = db["complaints"]
village_works_collection = db["village_works"]
schemes_collection = db["schemes"]
job_posts_collection = db["job_posts"]
job_applications_collection = db["job_applications"]
notifications_collection = db["notifications"]
villages_collection = db["villages"]
