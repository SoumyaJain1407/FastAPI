import time

from fastapi import FastAPI, Request
from starlette.middleware.base import BaseHTTPMiddleware

app = FastAPI()

class timermiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        response = await call_next(request)
        duration = time.time() - start_time
        print(f'request: {request.url.path} processed in {duration:.5f} seconds')
        return response

app.add_middleware(timermiddleware)

@app.get('/hello')
async def hello():
    for _ in range(10000000):
        pass
    return {'message': 'hello'}