


from datetime import datetime, timezone, timedelta
from joserfc import jwt, jwk
from joserfc.jwt import JWTClaimsRegistry
from joserfc.errors import JoseError
from fastapi import HTTPException

SECRET_KEY = 'my_secret'
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRY_MINUTES = 30

key = jwk.import_key(SECRET_KEY, 'oct')

def create_access_token(data: dict):
    header = {'alg': ALGORITHM}
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRY_MINUTES)
    payload = data.copy()
    payload.update({'exp': expire})

    return jwt.encode(header, payload, key)


def verify_token(token: str):
    try:
        claims = jwt.decode(token, key)

        claims_requests = JWTClaimsRegistry()
        claims_requests.validate(claims.claims)

        username = claims.claims.get('sub')

        if username is None:
            raise HTTPException(status_code=401, detail='Token missing')

        return username

    except JoseError:
        raise HTTPException(
            status_code=401,
            detail="Couldn't Validate Credentials"
        )
