from fastapi import FastAPI, Response, status, HTTPException, Depends

from droplet import Droplet
from droplet.http.auth import authenticate
from droplet.http.request import (
    RateLimitRequest, 
    ExistsRequest,
    GetRequest,
    GetBatchRequest
)
from droplet.core.exceptions import RateLimitExceededError



app = FastAPI(title='Droplet', dependencies=[Depends(authenticate)])
droplet = Droplet()



@app.post('/rate_limit')
def add_rate_limit(request: RateLimitRequest, response: Response):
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


@app.get('/exists')
def add_rate_limit(request: ExistsRequest, response: Response):
    try:
        if droplet.exists(request.key, request.namespace):
            response.status_code = status.HTTP_201_CREATED
            return { 'status': f'{request.key} found!' }
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Key not found'
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@app.get('/get')
def add_rate_limit(request: GetRequest, response: Response):
    try:
        value = droplet.get(request.key, request.namespace)
        response.status_code = status.HTTP_200_OK
        return value 
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@app.get('/get_batch')
def add_rate_limit(request: GetBatchRequest, response: Response):
    try:
        items = droplet.get_batch(request.keys, request.namespace)
        response.status_code = status.HTTP_200_OK
        return items 
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@app.delete('/clear')
def clear_droplet(response: Response):
    droplet.clear()

    response.status_code = status.HTTP_200_OK
    return { 'status': 'success' }
