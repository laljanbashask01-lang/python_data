from pymongo import MongoClient

# 1. Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# 2. Create/use a database
db = client["Employee"]

# 3. Create/use a collection
collection = db["myCollection1"]

# 4. Insert one document
collection.insert_one({"name": "sai", "age": 32, "city": "tenali"})

# 5. Insert multiple documents

records=[{
        'firstname':'John',
        'lastname':'Doe',
        'department':'Analytics',
        'qualification':'statistics',
        'age':35
        
        },
         {
        'firstname':'John ',
        'lastname':'Smith',
        'department':'Analytics',
        'qualification':'masters',
        'age':30
        
        },
        {
        'firstname':'Manish',
        'lastname':'Sen',
        'department':'Analytics',
        'qualification':'phd',
        'age':34
        
        },
        {
        'firstname':'Ram',
        'lastname':'Singh',
        'department':'Analytics',
        'qualification':'master',
        'age':32
        
        }]
collection.insert_many(records)

# 6. Retrieve and print all documents
for doc in collection.find():
    print(doc)

