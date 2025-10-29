import functools
import logging

# Настройка логгера
logging.basicConfig(level=logging.INFO)

def log_operation(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f"Выполняется операция: {func.__name__}")
        try:
            result = func(*args, **kwargs)
            logging.info(f"Операция {func.__name__} завершена успешно")
            return result
        except Exception as e:
            logging.error(f"Ошибка в операции {func.__name__}: {e}")
            raise
    return wrapper