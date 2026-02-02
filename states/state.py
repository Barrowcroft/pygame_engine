"""
The State class is the class from which all other game states are derived.
"""

from abc import ABC, abstractmethod
from configparser import ConfigParser

from pygame import Surface, event

from customlogger import Levels, log_trace


class State(ABC):
    """State

    The basic class for all game states.
    All other game states subclass this class.

    Args:
        ABC: this is an abstract base class.

    """

    #  PROPERTIES

    @property
    @log_trace(Levels.DEBUG)
    def next_state(self) -> str:
        """next_state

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
        self._next_state: str = ""
        self._done: bool = False

    @abstractmethod
    @log_trace(Levels.DEBUG)
    def handle_key_event(self, event_to_handle: event.Event) -> None:
        """handle_key_event

        Handles keyboard events.

        Args:
            event_to_handle (event.Event): the event to handle.
        """

    @abstractmethod
    @log_trace(Levels.DEBUG)
    def handle_mouse_event(self, event_to_handle: event.Event) -> None:
        """handle_mouse_event

        Handles mouse events.

        Args:
            event (event.Event): the event to handle.
        """

    @abstractmethod
    @log_trace(Levels.DEBUG)
    def handle_joystick_event(self, event_to_handle: event.Event) -> None:
        """handle_joystick_event

        Handles joystick events.

        Args:
            event_to_handle (event.Event): the event to handle.
        """

    @abstractmethod
    @log_trace(Levels.DEBUG)
    def update(self, dt: float, config: ConfigParser) -> None:
        """update

        Updates the class.

        Args:
            dt (float): the delta time.
            config (configparser.ConfigParser): the game configurtation.
        """

    @abstractmethod
    @log_trace(Levels.DEBUG)
    def render(self, surface: Surface, actual_fps: float) -> None:
        """render

        Renders the class.

        Args:
            surface (Surface): surface on which to render.
            actual_fps (float): the actual frames per second.
        """

    @abstractmethod
    @log_trace(Levels.DEBUG)
    def check_done(self) -> bool:
        """check_done

        Checks if the current state is completed.

        Returns:
            bool: true if completed.
        """
        return self._done
