import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
from fastapi import FastAPI

app= FastAPI
@app.get('/')
def index():
     return "hello world"