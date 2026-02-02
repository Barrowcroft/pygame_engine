"""
The main .py file provides the main program entry point;
it initilises the game environment and starts the controller.
"""

import os
from configparser import ConfigParser

from pygame import Surface
from pygame.time import Clock

import constants as c
import controller
import init
from customlogger import init_logging, log_level
from states.state import State


def main() -> None:
    """main

    The main program entry.

    Sets up/creates the config parser and reads settings.
    Sets the filename and logging level of the custom logger.
    Sets up all the elements of the game engine by calling methods from the init.py file.
    Starts the game controller.

    """
    #  Read the configuration file (create it if it doesn't exist) and get logging level.

    _config: ConfigParser = init.get_config(c.GAME_NAME)
    _logging_level = _config.get("logging", "logging_level")

    #  Set the logging level.

    _logging_filename = os.path.join(os.getcwd(), f"{c.GAME_NAME}.log")
    init_logging(_logging_filename)
    log_level(_logging_level)

    #  Get the pygame display surface.

    _display: Surface = init.get_display(c.GAME_TITLE, c.SCREEN_SIZE)

    #  Get the pygame clock.

    _clock: Clock = init.get_clock()

    #  Load the game states.

    _game_states: dict[str, State] = init.get_game_states()

    #  Get the controller and start the MAIN GAME LOOP.

    _controller: controller.Controller = init.get_controller(
        _config, _display, _clock, _game_states, c.INITIAL_STATE
    )
    _controller.run_game()


if __name__ == "__main__":
    main()
