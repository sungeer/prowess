from src import settings
from src.core.response import ok


def liveness(request):
    data = {
        'env': settings.ENVIRONMENT,
        'version': settings.VERSION,
    }
    return ok(data)
