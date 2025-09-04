from datetime import datetime

from .schemas import DealType

DEAL_DATA = [
    {
        'title': 'Сделка №1',
        'comment': 'Первая сделка',
        'created_at': datetime.now(),
        'persons_in_charge': [],
        'deal_type': DealType.purchase,
    },
    {
        'title': 'Сделка №2',
        'comment': 'Вторая сделка',
        'created_at': datetime.now(),
        'persons_in_charge': [],
        'deal_type': DealType.sale,
    },
    {
        'title': 'Сделка №3',
        'comment': 'Третья сделка',
        'created_at': datetime.now(),
        'persons_in_charge': [],
        'deal_type': DealType.purchase,
    },
    # Некорректные данные — deal_type передан строкой вместо Enum
    {
        'title': 'Некорректная сделка',
        'comment': 'Ошибка в типе сделки',
        'created_at': datetime.now(),
        'persons_in_charge': [],
        'deal_type': 'invalid_type',
    },
]
