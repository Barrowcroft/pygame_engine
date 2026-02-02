"""
The initialisation methods used by the main.py file.
"""

# Because pygame has no stub files.
# pylint: disable=no-member, no-name-in-module
# pyright: reportUnknownMemberType=false
# pyright: reportAttributeAccessIssue=false

# Because we want them:
# pylint: disable=too-many-instance-attributes
# pylint: disable=too-many-arguments
# pylint: disable=too-many-positional-arguments
# pylint: disable=too-few-public-methods

import os
from configparser import ConfigParser
from typing import Any, Tuple

from pygame import DOUBLEBUF, Surface, display, init, mixer
from pygame.time import Clock

import controller
from customlogger import Levels, log_trace
from states.state import State
from states.state1 import State1
from states.state2 import State2


@log_trace(Levels.INFO)
def get_config(name: str) -> ConfigParser:
    """get_config

    Args:
        name (str): filename to read from.

    Initialises the config parser and reads the config from the given file.
    If the config file does not exist it will be created and default logging level (INFO) set.

    Returns:
        _config_parser: the config parser.
    """
    #  Set up config file.

    _filename = os.path.join(os.getcwd(), f"{name}.ini")

    _config_parser: ConfigParser = ConfigParser()

    if os.path.exists(_filename):
        _config_parser.read(_filename)
    else:
        _config_parser["logging"] = {"logging_level": "INFO"}
        with open(_filename, "w", encoding="utf-8") as configfile:
            _config_parser.write(configfile)

    return _config_parser


@log_trace(Levels.INFO)
def get_display(game_title: str, screen_size: Tuple[int, int]) -> Surface:
    """get_display

    Initialises the pygame display.

    Args:
        game_title (str): the title for screen.
        screen_size (Tuple[int, int]): the screen size.

    Returns:
        Surface: the main game surface.
    """
    init()
    mixer.init()

    _flags = DOUBLEBUF

    _display: Surface = display.set_mode(screen_size, _flags)

    display.set_caption(game_title)

    return _display


@log_trace(Levels.INFO)
def get_clock() -> Clock:
    """get_clock

    Initialises the clock.

    Returns:
        Clock: the clock.
    """
    _clock: Clock = Clock()

    return _clock


@log_trace(Levels.INFO)
def get_game_states() -> dict[str, State]:
    """get_game_states

    Initialises the dictionary containing the game states.

    Returns:
        dict[str, State]: dictionary of game states.
    """

    _game_states: dict[str, Any] = {
        State1.__name__: State1,
        State2.__name__: State2,
    }

    return _game_states


@log_trace(Levels.INFO)
def get_controller(
    config: ConfigParser,
    surface: Surface,
    clock: Clock,
    gamestates: dict[str, State],
    starting_state: str,
) -> controller.Controller:
    """
    get_controller

    gets the game controller.

    Args:
        config (ConfigParser): the game confiuration.
        surface (Surface): the surface in which to display the game.
        gamestates (dict[str, State]): the dictionary of possible game states.
        starting_state (str): the starting game state.

    Returns:
        controller.Controller: the game controller.
    """
    _controller: controller.Controller = controller.Controller(
        config, surface, clock, gamestates, starting_state
    )

    return _controller
