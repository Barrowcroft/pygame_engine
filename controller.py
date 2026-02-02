"""
The 'contoller' module handles the main game loop.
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

from configparser import ConfigParser
from typing import Any

from pygame import SRCALPHA, Surface, display
from pygame.time import Clock

import eventhandler
from customlogger import Levels, log_trace
from states.state import State

FPS = 80


class Controller:
    """Controller

    The controller handles the running of the game state loop.
    It is given a starting game state and runs the game loop until the state changes.
    The controller then runs the new game state until another change happens. etc

    The controller calls the event handler to coordinate the handling of user input,
    and calls the current state to update and render itself, before updating the display.
    """

    @log_trace(Levels.INFO)
    def __init__(
        self,
        config: ConfigParser,
        thedisplay: Surface,
        clock: Clock,
        states: dict[str, Any],
        starting_state: str,
    ) -> None:
        """__init__

        Initalises the controller.

        Args:
            config (Configpoarser): the config parser.
            display (Surface): the display on which to render.
            clock (Clock): the game clock.
            States (Dict[str, Any]): the dictionary of game states.
            startingState (str): the tarting game state.
        """
        #  Save a reference to the config parser,
        #  so it can be passed to the update method of
        #  whatever the current state is.

        self._config: ConfigParser = config

        #  Setup surface and clock.

        self._display: Surface = thedisplay
        self._clock: Clock = clock

        #  Store game states for later reference.

        self._states: dict[str, Any] = states

        #  Start event handler for current state.

        self._current_state: State = self._states[starting_state]()
        self._event_handler: eventhandler.EventHandler = eventhandler.EventHandler(
            self._current_state
        )

    @log_trace(Levels.INFO)
    def run_game(self) -> None:
        """run_game

        THIS IS THE MAIN GAME LOOP.

        """
        #  Loop until the game is cancelled.

        _surface: Surface = Surface(self._display.get_size(), SRCALPHA)

        while True:
            #  Check to see if state has changed.

            if self._current_state.check_done():

                #  Get next state.

                self._current_state = self._states[self._current_state.next_state]()

                #  Update the event handler to handle the new state.

                self._event_handler.update_state(self._current_state)

            #  Clear display before render.

            self._display.fill((0, 0, 0, 255))

            #  Update clock and actual frames per second.

            dt: float = self._clock.tick(FPS) / 1000
            actual_fps: float = self._clock.get_fps()

            #  Handle events, update state and render.

            self._event_handler.handle_events()
            self._current_state.update(dt, self._config)
            self._current_state.render(_surface, actual_fps)

            #  Update display.

            self._display.blit(_surface, (0, 0))
            display.flip()  #  type: ignore
