from pymongo import MongoClient
client=MongoClient("mongodb://localhost:27017/")
db=client['vehicle']
collection=db['type']
# 4. Clear the collection to avoid duplicates on each run
collection.delete_many({})  # Deletes all existing documents
collection.insert_one({'type1':'car','model':'suzuki','no':1234})
collection.insert_many([{'type1':'car','model':'audi','no':234},
                       {'type1':'car','model':'bmw','no':134},
{'type1':'bike','model':'benz','no':124}])
for record in collection.find():
    print(record)
for record in collection.find({'model':'suzuki'}):
    print(record)
for record in collection.find({'model':{'$in':['suzuki','audi']}}):
    print(record)

                              