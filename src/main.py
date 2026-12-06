from werkzeug.wrappers import Request

from src.core.db import db
from src.core.errors import error_payload
from src.core.http import http
from src.core.logging import setup_logger
from src.core.request_id import request_id
from src.core.response import dumps
from src.routes import url_map
from src.routes import views


def _dispatch(request):
    endpoint, values = url_map.bind_to_environ(request.environ).match()

    if request.method == 'OPTIONS':
        return None, 204, {'Allow': 'POST, OPTIONS'}

    result = views[endpoint](request, **values)
    if isinstance(result, tuple):
        payload, status = result
    else:
        payload, status = result, 200
    return payload, status, {}


def _app(request):
    with request_id() as rid:
        try:
            payload, status, headers = _dispatch(request)
            resp = dumps(payload, status, headers)
        except Exception as exc:
            payload, status, headers = error_payload(exc, request)
            resp = dumps(payload, status, headers)
        resp.headers['X-Request-ID'] = rid
        return resp


def create_app():
    setup_logger()

    db.init()
    http.init()

    app = Request.application(_app)

    return app
