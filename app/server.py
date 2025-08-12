from flask import Flask
import json
from .about import me

app = Flask(__name__)#create an instance of flask class

#creating endpoints
@app.get("/")
def home():
    return "Hello world from flask server"

@app.get("/test")
def test():
    return "The is a test page"

@app.get("/api/version")
def version():
    return json.dumps("1.0")

@app.get("/api/about")
def about():
    return json.dumps(me)

