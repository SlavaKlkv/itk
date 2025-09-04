from pydantic import ValidationError

from files.task_3.const import DEAL_DATA
from files.task_3.deals_repository import DealsRepository
from files.task_3.schemas import Deal, User

if __name__ == '__main__':
    repo = DealsRepository(deal_model=Deal, user_model=User)

    print('=== Создание сделок ===')

    valid_deals: list[Deal] = []
    for i, payload in enumerate(DEAL_DATA, 1):
        try:
            valid_deals.append(Deal(**payload))
        except ValidationError as e:
            print(f'[WARN] payload #{i} is invalid and will be skipped:\n{e}')

    repo.create_deal(valid_deals)

    print('\n=== Все сделки (модели) ===')
    deals = repo.get_deals()
    if not deals:
        print('<пусто>')
    else:
        for deal in deals:
            print(deal)

    print('\n=== Все сделки (словари) ===')
    deal_dicts = repo.get_deals_dicts()
    if not deal_dicts:
        print('<пусто>')
    else:
        for deal_dict in deal_dicts:
            print(deal_dict)

    print('\n=== Обновление сделки ===')
    if deals:
        deal_id = deals[0].id
        repo.update_deal(deal_id, deal_update={'title': 'Обновлённая сделка'})
        print(repo.get_deal(deal_id))

    print('\n=== Удаление сделки ===')
    if deals:
        repo.delete_deal(deals[0].id)
        print(repo.get_deals())
