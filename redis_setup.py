import redis

r = redis.Redis(host='localhost',port=6379, db=0)

try:
    if r.ping():
        print('connected to redis')
except redis.ConnectionError:
    print('error in connection')

r.set('framework','FastAPI')

value = r.get('framework')
print(value.decode())