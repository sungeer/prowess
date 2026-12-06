from dotenv import load_dotenv

env_file = '/srv/envs/duchess.env'
load_dotenv(env_file)

bind = '0.0.0.0:8848'
chdir = '/srv/duchess'
pidfile = '/srv/run/duchess.pid'

preload_app = False  # don't modify

workers = 1
worker_class = 'gthread'  # enable multithreading
threads = 12

max_requests = 100000  # a hundred thousand
max_requests_jitter = 10000  # 10% jitter

errorlog = '/srv/logs/gunicorn.log'
