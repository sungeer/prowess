import logging

from werkzeug.serving import run_simple

from app import app

logging.getLogger('werkzeug').disabled = True

run_simple(
    '127.0.0.1',
    8848,
    app,
    threaded=True,
)
