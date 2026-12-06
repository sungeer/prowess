import uuid
from contextlib import contextmanager

from src.core.ctx import request_id_var


@contextmanager
def request_id():
    rid = uuid.uuid4().hex[:18]
    token = request_id_var.set(rid)
    try:
        yield rid
    finally:
        request_id_var.reset(token)
