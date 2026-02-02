"""
An example instance of a game state.
"""

import sys
from configparser import ConfigParser

from pygame import (  # pylint: disable=no-name-in-module
    K_ESCAPE,
    K_SPACE,
    Surface,
    event,
)
from pygame import quit as pgquit  # pylint: disable=no-name-in-module

from customlogger import Levels, log_trace
from states.state import State


class State2(State):
    """State2

    Args:
        State: this subclasses State.
    """

    #  PROPERTIES

    @property
    @log_trace(Levels.DEBUG)
    def next_state(self) -> str:
        """nextState

        Gets the next game state.

        Returns:
            str: the next game state.
        """
        return self._next_state

    #  GAME LOOP METHODS

    @log_trace(Levels.INFO)
    def __init__(self) -> None:
        """__init__

        Initialises the game state.

        """
        super().__init__()

    @log_trace(Levels.DEBUG)
    def handle_key_event(self, event_to_handle: event.Event) -> None:
        """handleKeyEvent

        Handles keyboard events.

        Args:
            event (event.Event): the event to handle.
        """

        if event_to_handle.key == K_ESCAPE:  # pylint: disable=no-member
            self._next_state: str = ""
            self._done: bool = True
            pgquit()  # pylint: disable=no-member
            sys.exit()

        if event_to_handle.key == K_SPACE:  # pylint: disable=no-member
            self._next_state: str = "State1"
            self._done: bool = True

    @log_trace(Levels.DEBUG)
    def handle_mouse_event(self, event_to_handle: event.Event) -> None:
        """handleMouseEvent

        Handles mouse events.

        Args:
            event_to_handle (event.Event): the event to handle.
        """

    @log_trace(Levels.DEBUG)
    def handle_joystick_event(self, event_to_handle: event.Event) -> None:
        """handleJoystickEvent

        Handles joystick events.

        Args:
            event_to_handle (event.Event): the event to handle.
        """

    @log_trace(Levels.DEBUG)
    def update(self, dt: float, config: ConfigParser) -> None:
        """update

        Updates the class.

        Args:
            dt (float): the delta time.
            config (configparser.ConfigParser): the game configurtation.
        """

    @log_trace(Levels.DEBUG)
    def render(self, surface: Surface, actual_fps: float) -> None:
        """render

        Renders the class.

        Args:
            surface (Surface): surface on which to render.
            actual_fps (float): actual frames per second.
        """
        surface.fill((0, 0, 255))

    @log_trace(Levels.DEBUG)
    def check_done(self) -> bool:
        """checkDone

        Checks if the current state is completed.

        Returns:
            bool: true if completed.
        """

        return self._done
