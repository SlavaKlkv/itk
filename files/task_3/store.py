from __future__ import annotations


class StoreDescriptor:
    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, '_store_data', {}).copy()

    def __set__(self, instance, value):
        if not isinstance(value, dict):
            raise ValueError('Хранилище должно быть словарём')
        setattr(instance, '_store_data', value)

    def __delete__(self, instance):
        if hasattr(instance, '_store_data'):
            delattr(instance, '_store_data')


class DealsStore:
    _instance: DealsStore | None = None
    _data = StoreDescriptor()

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self, '_store_data'):
            setattr(self, '_store_data', {})

    def get_store(self) -> dict:
        return self._data

    def set_store_data(self, data: dict) -> None:
        self._data = data
