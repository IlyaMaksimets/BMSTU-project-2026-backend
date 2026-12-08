from fastapi import Request, HTTPException

def check_not_authorized(request: Request):
    if 'username' in request.session:
        raise HTTPException(status_code=400, detail="Already authorized")


def check_authorized(request: Request):
    if 'username' not in request.session:
        raise HTTPException(status_code=401, detail="Unauthorized")