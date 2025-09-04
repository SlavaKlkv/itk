from files.task_3.store import DealsStore
from settings.settings import Setting


class DatabaseSession:
    def __init__(self, store: DealsStore | None = None):
        self._db_connection_url = Setting().db_connection_url
        self._store = store or DealsStore()

    def __enter__(self) -> DealsStore:
        print(f'[DB] Подключение к базе: {self._db_connection_url}')
        print('[DB] Соединение успешно установлено.')
        return self._store

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        print(f'[DB] Отключение от базы: {self._db_connection_url}')
        print('[DB] Соединение закрыто.')
