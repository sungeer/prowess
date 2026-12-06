from sqlalchemy import create_engine

from src import settings


class _Engine:

    def __init__(self):
        self._engine = None

    def init(self):
        self._engine = create_engine(
            settings.DB_URL,
            echo=False,
            pool_size=8,
            max_overflow=4,
            pool_timeout=5,
            pool_recycle=1800,
            pool_pre_ping=True,
            connect_args={
                'connect_timeout': 10,
                'read_timeout': 10,
                'write_timeout': 10,
            },
        )

    def get(self):
        if self._engine is None:
            raise RuntimeError('Engine not initialized')
        return self._engine

    def connect(self):
        return self.get().connect()

    def begin(self):
        return self.get().begin()

    def dispose(self):
        if self._engine is not None:
            self._engine.dispose()


db = _Engine()
