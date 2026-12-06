import json

from werkzeug.wrappers import Response

from src.utils.serial import JSONExtendEncoder


def dumps(payload, status=200, headers=None):
    if status == 204:
        resp = Response(status=status, headers=headers)
        resp.headers.pop('Content-Type', None)
        return resp
    body = json.dumps(payload, cls=JSONExtendEncoder, ensure_ascii=False)
    return Response(body, status=status, headers=headers, mimetype='application/json')


def ok(data=None, http_status=200):
    return {'success': True, 'data': data}, http_status


def fail(message: str, http_status: int, code: str):
    return {'success': False, 'code': code, 'message': message}, http_status
