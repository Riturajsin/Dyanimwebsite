from pymongo import MongoClient
client=MongoClient("mongodb+srv://riturajsingh:ritu2004@cluster0.p8efnn3.mongodb.net/?appName=Cluster0")
mydb=client['portfoliodb']
mycol=mydb['profile']
mycol.insert_one({
    "name":"Rituraj",
    "email":"r@demo.com"
}) 