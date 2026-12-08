from enum import StrEnum
import copy

class StaffRole(StrEnum):
    COMMON = "COMMON"
    MOD = "MOD"
    HEAD_MOD = "HEAD_MOD"
    CO_FOUNDER = "CO_FOUNDER"
    FOUNDER = "FOUNDER"

class DatabaseStatus(StrEnum):
    OK = "OK"
    NOT_FOUND = "NOT_FOUND"
    USER_ALREADY_EXISTS = "USER_ALREADY_EXISTS"
    USER_NOT_FOUND = "USER_NOT_FOUND"
    PASSWORD_INCORRECT = "PASSWORD_INCORRECT"
    SESSION_EXPIRED = "SESSION_EXPIRED"

class DatabaseResponse:
    body: dict = None
    status: str

    def __init__(self, status, body = None):
        self.body = copy.deepcopy(body)
        self.status = status
