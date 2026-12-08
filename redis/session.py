from typing import Optional
from pydantic import BaseModel

class SessionData(BaseModel):
    user_id: int
    username: str
    role: str = "user"
    ip_address: Optional[str] = None


class RedisSessionManager:
    def __init__(self, redis_client, default_ttl: int = 1800):
        self.redis = redis_client
        self.default_ttl = default_ttl

    # create_session()
    # get_session()
    # delete_session()
    # update_session()