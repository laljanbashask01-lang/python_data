from pymongo import MongoClient

# 1. Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# 2. Create/use a database
db = client["myDatabase"]

# 3. Create/use a collection
collection = db["myCollection"]
collection.delete_many({})

# 4. Insert one document
collection.insert_one({"name": "John", "age": 30, "city": "New York"})

# 5. Insert multiple documents
collection.insert_many([
    {"name": "Alice", "age": 25, "city": "London"},
    {"name": "Bob", "age": 27, "city": "Paris"}
])
# 6. Retrieve and print all documents
for doc in collection.find():
    print(doc)
