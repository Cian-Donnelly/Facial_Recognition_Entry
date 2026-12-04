import os # Imports the operating system
from enum import member

from pymongo import MongoClient # Import mongo clients
from dotenv import load_dotenv # Get details from env file

# Load environment variables from the '.env' file
load_dotenv()

# Get the MongoDB connection string
MONGODB_URI = os.getenv("MONGODB_URI")

# Connect to MongoDB
client = MongoClient(MONGODB_URI)

# Select the database
db = client["community_entry"]

# Select the members collection
members_collection = db["members"]

# Function to test connection
def test_connection():
    try:
        client.admin.command("ping")
        print("The MongoDB Connection Was Successful!")

        return True

    except Exception as error:
        print ("The MongoDB connection has failed:", error)

        return False

# Function to add a member to the database
def add_test_member():
    member = {
        "member_id": "M001",
        "name": "Test Member",
        "status": "active"
    }

    result = members_collection.insert_one(member)

    print("Member successfully added!")
    print("MongoDB document ID:", result.inserted_id)

# Function to find a member in the database
def find_member(member_id):
    member = members_collection.find_one(
        {"member_id": member_id}
    )

    if member:
        print("Member found!")
        print("Name:", member["name"])
        print("Status:", member["status"])
    else:
        print("Member not found.")

    return member

if __name__ == "__main__":
    if test_connection():
        find_member("M001")