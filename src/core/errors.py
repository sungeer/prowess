from loguru import logger
from werkzeug.exceptions import HTTPException

from src.core.response import fail
from src.utils.api_errors import ApiError
from src.utils.error_codes import ErrCode


def error_payload(exc, request):
    if isinstance(exc, ApiError):
        logger.info(
            '[app error] method={}, path={}, http_code={}, code={}, msg={}',
            request.method, request.path, exc.http_code, exc.code, exc.msg,
        )
        payload, status = fail(exc.msg, exc.http_code, exc.code)
        return payload, status, {}

    if isinstance(exc, HTTPException):
        logger.info(
            '[http error] method={}, path={}, http_code={}, msg={}',
            request.method, request.path, exc.code, exc.description,
        )
        payload, status = fail(exc.description, exc.code, f'HTTP_{exc.code}')
        return payload, status, dict(exc.get_headers(request.environ))

    logger.opt(exception=exc).error('[server error] path={}', request.path)
    payload, status = fail('server error', 500, ErrCode.SERVER_ERROR)
    return payload, status, {}
