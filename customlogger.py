"""
The custom logger provides a decorator to add logging code to any method or function.
"""

import enum
import logging
from typing import Any, Callable


class Levels(enum.Enum):
    """Enumerates the logging levels"""

    DEBUG = 10
    INFO = 20
    WARNING = 30
    ERROR = 40
    CRITICAL = 50


def init_logging(filename: str) -> None:
    """init_logging

    Initialises the logger with a given filename and default logging level.

    Args:
        None
    """
    for handler in logging.root.handlers[:]:
        logging.root.removeHandler(handler)

    logging.basicConfig(
        level=logging.DEBUG,
        filename=filename,
        filemode="w",
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def log_level(level: str) -> None:
    """log_level

    Sets the logging level for the default logger.

    Args:
        level (str): the new logging level.
    """
    logger: logging.Logger = logging.getLogger()
    logger.setLevel(level)


def log_trace(level: Levels) -> Callable[..., Any]:
    """log_trace

    Decorates a function/method with logging code.

    Args:
        level (Levels): the logging level of the message.

    Returns:
        Callable[..., Any]: the decorated function/method.
    """

    def inner_log_trace(func: Callable[..., Any]) -> Callable[..., Any]:

        def logged_func(*args: Any, **kwargs: Any):
            message: str = (
                f"Function '{func.__module__}' '{func.__name__}' "
                f"with *args {args} and **kwargs {kwargs}."
            )
            if level == Levels.DEBUG:
                logging.debug(message)
            if level == Levels.INFO:
                logging.info(message)
            if level == Levels.WARNING:
                logging.warning(message)
            if level == Levels.ERROR:
                logging.error(message)
            if level == Levels.CRITICAL:
                logging.critical(message)
            return func(*args, **kwargs)

        return logged_func

    return inner_log_trace
