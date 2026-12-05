## fastapi dev api_2.py -- here dev means we are opening in development moe. 
## api_2 is the file name that fastapi is trying tor run. 
from typing import Annotated
from fastapi import FastAPI, HTTPException, Path, Query

app = FastAPI(title="Work-Order API")

WORK_ORDERS = {
    1001 : {"id": 1001, "machine_id": "CONV-07", "issue":"Belt shipping", "status": "OPEN"},
    1002 : {"id": 1002, "machine_id": "PUMP-08", "issue":"Seal Leak", "status": "CLOSED"},
    1003 : {"id": 1003, "machine_id": "CONV-09", "issue":"Motor Noise", "status": "OPEN"}
}

####### Version 1 of the API    #######


@app.get("/work-orders/{work_order_id}") 
### Here  this is what is called decorator. It is a way to define the route for the API endpoint. 
# The route is defined as /work-orders/{work_order_id} where work_order_id is a path parameter that will be passed to the function get_work_order.

def get_work_order(work_order_id): 
    work_order = WORK_ORDERS.get(work_order_id)
    # Here, the work-order input will be reffered as a string as every thing inside the url is generally a string. 
    # So, if we enter 1001 as the work_order_id then it will return None because 1001 is not in the WORK_ORDERS dictionary.
    # here say if someone entered 1004 as the work_order_id then it will return None because 1004 is not in the WORK_ORDERS dictionary. 
    # and then we catch it in the next sentence
    
    if work_order is None:
        raise HTTPException(status_code=404, detail="Work order not found")
    
    return work_order




####### Version 2 of the API    #######


@app.get("/work-orders-v2/{work_order_id}") 

def get_work_order(work_order_id: int): 
    
    work_order = WORK_ORDERS.get(work_order_id) 
    # Here, the work-order input will be reffered as a string and the inital key value pair defined for the orders is not string. 
        # So we mentioned it with a type hint to an int, this is a way to tell python what kind of parameter we are expecting. 
    
    if work_order is None:
        raise HTTPException(status_code=404, detail="Work order not found")
    
    return work_order

# localhost:8000/work-orders-v2/1001  => {"id":1001,"machine_id":"CONV-07","issue":"Belt shipping","status":"OPEN"}
# localhost:8000/work-orders-v2/1004  => {"detail":"Work order not found"}


####### Version 3 of the API    #######
@app.get("/work-orders-v3/{work_order_id}") 

def get_work_order(work_order_id: Annotated[int, Path(gt=1000)]): 
    # Here we are using Annotated to add validation to the path parameter along with the type hint of int and saying that work_order_id should be an integer greater than 1000.
    work_order = WORK_ORDERS.get(work_order_id) 
    # here say if someone entered 1004 as the work_order_id then it will return None because 1004 is not in the WORK_ORDERS dictionary. 
    
    if work_order is None:
        raise HTTPException(status_code=404, detail="Work order not found")
    
    return work_order
