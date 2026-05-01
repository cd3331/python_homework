import logging

# Logger setup
logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log", "a"))


# Task 1: logger_decorator
def logger_decorator(func):
    def wrapper(*args, **kwargs):
        logger.info(f"function: {func.__name__}")
        logger.info(f"positional parameters: {list(args) if args else 'none'}")
        logger.info(f"keyword parameters: {dict(kwargs) if kwargs else 'none'}")
        result = func(*args, **kwargs)
        logger.info(f"return: {result}")
        return result
    return wrapper


# Three decorated functions
@logger_decorator
def say_hello():
    print("Hello, World!")


@logger_decorator
def all_true(*args):
    return True


@logger_decorator
def get_decorator(**kwargs):
    return logger_decorator


# Mainline
if __name__ == "__main__":
    say_hello()
    all_true(1, 2, 3, "four")
    get_decorator(name="Chandra", course="Python 100")