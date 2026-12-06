from werkzeug.routing import Map
from werkzeug.routing import Rule

from src.domains.health import views as health_views
from src.domains.users import views as user_views


ROUTES = (
    # 健康检查
    ('/healthz.liveness', health_views.liveness),

    # 用户
    ('/users.get', user_views.get_user),
    ('/users.get_by_username', user_views.get_user_by_username),
    ('/users.get_by_email', user_views.get_user_by_email),
    ('/users.list', user_views.list_users),
    ('/users.count', user_views.count_users),
    ('/users.create', user_views.create_user),
    ('/users.update', user_views.update_user),
    ('/users.delete', user_views.delete_user),
)

url_map = Map([
    Rule(path, endpoint=path, methods=['POST', 'OPTIONS'])
    for path, _ in ROUTES
])

views = dict(ROUTES)
