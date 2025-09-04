from __future__ import annotations

from typing import Iterable, Type

from files.task_3.db_connection import DatabaseSession
from files.task_3.schemas import Deal, User
from files.task_3.store import DealsStore


def _make_model_property(attr_name: str, model_label: str):
    def getter(self):
        value = getattr(self, attr_name, None)
        if value is None:
            raise ValueError(f'{model_label} model is not set')
        return value

    def setter(self, value):
        current = getattr(self, attr_name, None)
        if current is not None and current is not value:
            raise ValueError(
                f'{model_label} model is already set and cannot be changed'
            )
        setattr(self, attr_name, value)

    def deleter(self):
        setattr(self, attr_name, None)

    return property(getter, setter, deleter)


class DealsRepository:
    def __init__(
        self,
        *,
        deal_model: Type[Deal],
        user_model: Type[User],
        db_context_class: type[DatabaseSession] = DatabaseSession,
        store: DealsStore | None = None,
    ) -> None:
        self.__db_context_class = db_context_class
        self.__store = store or DealsStore()

        self.deal_model = deal_model
        self.user_model = user_model

    deal_model = _make_model_property('_deal_model', 'Deal')
    user_model = _make_model_property('_user_model', 'User')

    def create_deal(self, deals: Deal | Iterable[Deal]) -> None:
        items: list[Deal]
        if isinstance(deals, Deal):
            items = [deals]
        else:
            items = list(deals)
        errors: list[str] = []

        with self.__db_context_class(self.__store) as store:
            data = store.get_store()  # dict[str, Deal]

            for deal in items:
                try:
                    data[deal.id] = deal
                except Exception as exc:
                    errors.append(f'{deal.title or deal.id}: {exc!r}')

            store.set_store_data(data)

        if errors:
            print('[REPO] CREATE errors:')
            for msg in errors:
                print(' -', msg)

    def get_deals(self) -> list[Deal]:
        with self.__db_context_class(self.__store) as store:
            return list(store.get_store().values())

    def get_deals_dicts(self) -> list[dict]:
        """Возвращает список словарей (camelCase через by_alias=True)."""
        with self.__db_context_class(self.__store) as store:
            return [
                d.model_dump(by_alias=True) for d in store.get_store().values()
            ]

    def get_deal(self, deal_id: str) -> Deal | None:
        with self.__db_context_class(self.__store) as store:
            return store.get_store().get(deal_id)

    def delete_deal(self, deal_id: str) -> None:
        with self.__db_context_class(self.__store) as store:
            data = store.get_store()
            data.pop(deal_id, None)
            store.set_store_data(data)

    @staticmethod
    def _resolve_user_index(
        persons_list: list[User],
        user_id: str | None,
        user_index: int | None,
    ) -> int | None:
        if user_id is not None:
            for index, user in enumerate(persons_list):
                if user.id == user_id:
                    return index
            return None

        if user_index is not None:
            return user_index if 0 <= user_index < len(persons_list) else None

        return 0 if persons_list else None

    def update_deal(
        self,
        deal_id: str,
        *,
        deal_update: dict | None = None,
        user_update: dict | None = None,
        user_id: str | None = None,
        user_index: int | None = None,
    ) -> Deal | None:
        if deal_update and user_update:
            return None

        with self.__db_context_class(self.__store) as store:
            data = store.get_store()
            deal = data.get(deal_id)
            if deal is None:
                return None

            updated: Deal | None = None

            if deal_update:
                updated = deal.model_copy(update=deal_update)
                data[deal_id] = updated

            elif user_update:
                persons_list = list(deal.persons_in_charge)

                target_index = self._resolve_user_index(
                    persons_list, user_id, user_index
                )

                if target_index is not None:
                    target_user = persons_list[target_index]
                    updated_user = target_user.model_copy(update=user_update)
                    persons_list[target_index] = updated_user
                    updated = deal.model_copy(
                        update={'persons_in_charge': persons_list}
                    )
                    data[deal_id] = updated

            if updated is not None:
                store.set_store_data(data)

            return updated
