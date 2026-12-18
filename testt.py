import pymongo
# print("pyMongo Here...")
myclient=pymongo.MongoClient("mongodb://localhost:27017/")
# mydb=myclient["mydatabase"]
# print("database created..")
# dblist=myclient.list_database_names()
# if "FAM" in dblist:
#     print("The database exists.")
# else:
#     print("doesn't exists.")
# mydb = myclient['FAM']
# mycol=mydb["details"]
# print("collection created")
mydb=myclient['FAM']
# print(mydb.list_collection_names())
# collist= mydb.list_collection_names()
# if "details" in collist:
#     print("The collection exists.")
mycol= mydb["details"]
# 
# mylist=[
#     {"name":"Amy","address":"Apple st 652"},
#     {"name":"Hannah","address":"Mountain 21"},
#     {"name":"Michael","address":"Valley 345"},
#     {"name":"Sandy","address":"ocean blyd 2"},
#     {"name":"Betty","address":"Green Grass 1"},
#     {"name":"Richard","address":"Sky st 331"},
#     {"name":"Susan","address":"One way 98"},
#     {"name":"Vicky","address":"Yellow Garden 2"},
#     {"name":"Ben","address":"park Lane 38"},
#     {"name":"William","address":"Central st 954"},
#     {"name":"Chuck","address":"Main Road 989"},
#     {"name":"Viola","address":"Sideway 1633"},
# ]
# x=mycol.insert_many(mylist)
# print("done")
# mylist=[
# {"_id":1,"name":"John","address":"Highway 37"},
# {"_id":2,"name":"Peter","address":"Lowstreet 27"},
# {"_id":3,"name":"Amy","address":"Apple st 652"},
# {"_id":4,"name":"Hannah","address":"Mountain 21"},
# {"_id":5,"name":"Michael","address":"Valley 345"},
# {"_id":6,"name":"Sandy","address":"ocean blyd 2"},
# {"_id":7,"name":"Betty","address":"Green Grass 1"},
# {"_id":8,"name":"Richard","address":"Sky st 331"},
# {"_id":9,"name":"Susan","address":"One way 98"},
# {"_id":10,"name":"Vicky","address":"Yellow Garden 2"},
# {"_id":11,"name":"Ben","address":"park Lane 38"},
# {"_id":12,"name":"William","address":"Central st 954"},
# {"_id":13,"name":"Chuck","address":"Main Road 989"},
# {"_id":14,"name":"Viola","address":"Sideway 1633"},
# ]
# x=mycol.insert_many(mylist)
# print(x.inserted_ids)
# print("done")
# x=mycol.find_one()
# print(x)
# for x in mycol.find():
#    print(x)
# for x in mycol.find({},{"_id":0,"name": 1,"address":1}):
#     print(x)
# for x in mycol.find({},{"address":0}):
#     print(x)
# myquery={"address":{"$gt":"S"}}
# mydoc=mycol.find(myquery)
# for x in mydoc:
#     print(x)
# myquery={"address":"park Lane 38"}
# mydoc=mycol.find(myquery)
# for x in mydoc:
#     print(x)
# myquery={"address":{"$regex":"^S"}}
# mydoc=mycol.find(myquery)
# for x in mydoc:
#    print(x)
# mydoc=mycol.find().sort("name")
# for x in mydoc:
#     print(x)
# mydoc=mycol.find().sort("name",-1)
# for x in mydoc:
#     print(x)
# myquery={"address":{"$regex":"^S"}}
# x=mycol.delete_many(myquery)
# print(x.deleted_count,"document deleted.")
# x=mycol.delete_many({})
# print(x.deleted_count,"document deleted.")
# mycol.drop()
# myquery={"address":"Valley 345"}
# newvalues={"$set":{"address":"Canyon 123"}}
# mycol.update_one(myquery,newvalues)
# for x in mycol.find():
#     print(x)
# myquery={"address":{"$regex":"^s"}}
# newvalues={"$set":{"name":"Minnie"}}
# x=mycol.update_many(myquery,newvalues)
# print(x.modified_count,"document updated")
myresult=mycol.find().limit(5)
for x in myresult:
    print(x)
