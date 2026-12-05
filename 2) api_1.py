## fastapi dev api_1.py -- here dev means we are opening in development moe. 
## api_1 is the file name that fastapi is trying tor run. N

from fastapi import FastAPI

app = FastAPI(title="Work-Order API")
@app.get("/")
def health_check():
    return {"status": "OK", "service": "Work-Order-API"}

@app.get("/hello-world")
def health_check():
    return {"status": "OK", "service": "Work-Order-API", "data": "Hello-World!"}


## what all of this means is that when you run localhost:8000/ you will get the response {"status": "OK", "service": "Work-Order-API"} 
# and when you run localhost:8000/hello-world you will get the response {"status": "OK", "service": "Work-Order-API", "data": "Hello-World!"}
# and if you run localhost:8000/fde you will not get anything but in a handled way. 