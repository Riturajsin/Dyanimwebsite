from pymongo import MongoClient
from flask import Flask,render_template
client=MongoClient("mongodb+srv://riturajsingh:ritu2004@cluster0.p8efnn3.mongodb.net/?appName=Cluster0")
mydb=client['portfoliodb']
mycol=mydb['profile']
data=mycol.find_one()
app=Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html', name=data['name'])

if __name__ == '__main__':
    app.run(debug=True)