from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')

db = client['qdatabase']

collection = db['users']

user1 = {'name': 'SAliB', 'age': 30, 'email': 'salib@gmail.com'}
user2 = {'name': 'BA', 'age': 25, 'email': 'bagher@example.com'}

result = collection.insert_one(user1)
print("Inserted id: ", result.inserted_id)

result = collection.insert_many([user2])
print("Inserted id: ", result.inserted_ids)

result = collection.find_one({'name': 'SAliB'})
print('Found document: ', result)

results = collection.find()
print('All documents: ')
for result in results:
    print(result)

collection.update_one({'name': 'SAliB'}, {'$set': {'age': 35}})
collection.update_many({'age': {"$lt": 18}}, {'$set': {'status': 'Inactive'}})
collection.delete_one({'name': 'BA'})
collection.delete_many({'age': {"&gt": 30}})

results = collection.aggregate([{"$match": {'age': {"$gt": 25}}}])
for result in results:
    print(result)

results = collection.aggregate([{"$group": {"_id": "$age", "count": {"$sum": 1}}}])
for result in results:
    print(result)

results = collection.aggregate([{"$limit": 5}])
for result in results:
    print(result)

results = collection.aggregate([{"sort": {"age": -1}}, {"$limit": 5}])
for result in results:
    print(result)


