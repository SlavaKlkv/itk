from pydantic import ValidationError

from .validate_call import multiply


def test_validate_call() -> None:
    # Корректный вызов
    print('=== Корректный вызов ===')
    try:
        result_ok = multiply('3', '5')  # Преобразование декоратором
        print(f'Результат (3 * 5) = {result_ok}')
    except (ValidationError, TypeError, ValueError) as e:
        print(f'Ошибка при корректном вызове: {type(e).__name__}: {e}')
    finally:
        print('finally: завершение обработки корректного случая')

    # Некорректный вызов
    print('\n=== Некорректный вызов ===')
    try:
        # Передаются непреобразуемые в числа аргументы
        bad_result = multiply('a', 'b')
        print(f"Результат ('a' * 'b') = {bad_result}")
    except (ValidationError, TypeError, ValueError) as e:
        print(
            'Ожидаемая ошибка при некорректном вызове: '
            f'{type(e).__name__}: {e}'
        )
    finally:
        print('finally: завершение обработки некорректного случая')
