from fastapi import FastAPI, Response, status, HTTPException, Depends

from droplet import Droplet
from droplet.http.auth import authenticate
from droplet.http.request import (
    RateLimitRequest, 
    ExistsRequest,
    GetRequest,
    GetBatchRequest,
    SetRequest,
    SetBatchRequest,
    DeleteRequest,
    DeleteBatchRequest,
    EqualToRequest,
    CompareAndSetRequest,
    TTLRequest,
    CounterRequest
)
from droplet.core.exceptions import RateLimitExceededError



app = FastAPI(title='Droplet', dependencies=[Depends(authenticate)])
droplet = Droplet()



################################################################
#                       RATE LIMITER ROUTES                    #
################################################################

@app.post('/rate_limiter')
def rate_limit(request: RateLimitRequest, response: Response):
    try:
        droplet.consume_rate_limit(
            request.key,
            request.limit,
            request.window,
            request.namespace
        )
        response.status_code = status.HTTP_201_CREATED
        return { 'status': 'valid' }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except RateLimitExceededError as e:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=str(e)
        )



################################################################
#                       GET ROUTES                             #
################################################################

@app.get('/get')
def get(response: Response, request: GetRequest = Depends()):
    try:
        value = droplet.get(request.key, request.namespace)
        response.status_code = status.HTTP_200_OK
        return value 
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )



@app.post('/get_batch')
def get_batch(request: GetBatchRequest, response: Response):
    try:
        items = droplet.get_batch(request.keys, request.namespace)
        response.status_code = status.HTTP_200_OK
        return items
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )



@app.post('/equal_to')
def equal_to(request: EqualToRequest, response: Response):
    try:
        matches = droplet.equal_to(request.value)
        response.status_code = status.HTTP_200_OK
        return matches 
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )



@app.get('/namespace/{namespace}')
def get_namespace(namespace: str, response: Response):
    try:
        pairs = droplet.get_namespace(namespace)
        response.status_code = status.HTTP_200_OK
        return pairs
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )



@app.get('/ttl')
def ttl(response: Response, request: TTLRequest = Depends()):
    try:
        remaining_time = droplet.ttl(request.key, request.namespace)
        response.status_code = status.HTTP_200_OK
        return remaining_time
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


################################################################
#                       SET ROUTES                             #
################################################################

@app.put('/increment')
def increment(request: CounterRequest, response: Response):
    try:
        new_value = droplet.increment(
            request.key,
            request.amount,
            request.namespace
        )
        response.status_code = status.HTTP_200_OK
        return new_value
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )



@app.put('/decrement')
def decrement(request: CounterRequest, response: Response):
    try:
        new_value = droplet.decrement(
            request.key,
            request.amount,
            request.namespace
        )
        response.status_code = status.HTTP_200_OK
        return new_value
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )



@app.put('/compare_and_set')
def compare_and_set(request: CompareAndSetRequest, response: Response):
    try:
        value = droplet.compare_and_set(
            request.key,
            request.expected,
            request.new_value,
            request.ttl,
            request.namespace
        )
        response.status_code = status.HTTP_200_OK
        return value
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )



@app.post('/set')
def set(request: SetRequest, response: Response):
    try:
        value = droplet.set(
            request.key,
            request.value,
            request.ttl, 
            request.namespace
        )
        response.status_code = status.HTTP_201_CREATED
        return value
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )



@app.post('/set_batch')
def set_batch(request: SetBatchRequest, response: Response):
    try:
        value = droplet.set_batch(
            request.pairs,
            request.ttl,
            request.namespace
        )
        response.status_code = status.HTTP_201_CREATED
        return value
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )



################################################################
#                       DELETE ROUTES                          #
################################################################

@app.delete('/delete')
def delete(response: Response, request: DeleteRequest = Depends()):
    try:
        value = droplet.delete(request.key, request.namespace)
        response.status_code = status.HTTP_200_OK
        return value
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )



@app.post('/delete_batch')
def delete_batch(request: DeleteBatchRequest, response: Response):
    try:
        value = droplet.delete_batch(request.keys, request.namespace)
        response.status_code = status.HTTP_200_OK
        return value
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )



################################################################
#                       UTIL ROUTES                            #
################################################################

@app.get('/exists')
def exists(response: Response, request: ExistsRequest = Depends()):
    try:
        if droplet.exists(request.key, request.namespace):
            response.status_code = status.HTTP_201_CREATED
            return { 'exists': True }
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Key not found'
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )



@app.get('/keys')
def keys(response: Response):
    keys = droplet.keys()
    response.status_code = status.HTTP_200_OK
    return keys



@app.get('/values')
def keys(response: Response):
    values = droplet.values()
    response.status_code = status.HTTP_200_OK
    return values



@app.get('/view')
def keys(response: Response):
    view = droplet.view()
    response.status_code = status.HTTP_200_OK
    return view



@app.get('/count')
def keys(response: Response):
    number_of_keys = droplet.count()
    response.status_code = status.HTTP_200_OK
    return number_of_keys



# @app.get('/size')
# def keys(response: Response):
#     size = droplet.get_size()
#     response.status_code = status.HTTP_200_OK
#     return size



@app.delete('/clear')
def clear_droplet(response: Response):
    droplet.clear()

    response.status_code = status.HTTP_200_OK
    return { 'status': 'success' }
