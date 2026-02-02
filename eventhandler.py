"""
The event handler coordinates the handling of events by the current state.
"""

# pylint: disable=no-name-in-module

import sys

from pygame import (
    JOYAXISMOTION,
    JOYBALLMOTION,
    JOYBUTTONDOWN,
    JOYBUTTONUP,
    JOYHATMOTION,
    KEYDOWN,
    MOUSEBUTTONDOWN,
    MOUSEBUTTONUP,
    MOUSEMOTION,
    MOUSEWHEEL,
    QUIT,
    event,
)

from customlogger import Levels, log_trace
from states.state import State


class EventHandler:
    """EventHandler

    The event handler manages the event handlers of the current state.

    """

    @log_trace(Levels.INFO)
    def __init__(self, current_state: State) -> None:
        """__init__

        Initialises the event handler.

        Args:
            current_state (State): Initial game state whose event handlers need to be managed.
        """
        #  Store current game state.

        self._current_state: State = current_state

    @log_trace(Levels.DEBUG)
    def handle_events(self) -> None:
        """handle_events

        Calls each of the event handlers for the current state.
        """
        #  Call event handlers for each event.

        for _event in event.get():

            self.check_quit_event(_event)

            if _event.type == KEYDOWN:
                self.check_key_event(_event)

            if _event.type in [
                MOUSEMOTION,
                MOUSEWHEEL,
                MOUSEBUTTONDOWN,
                MOUSEBUTTONUP,
            ]:
                self.check_mouse_event(_event)

            if _event.type in [
                JOYAXISMOTION,
                JOYBUTTONDOWN,
                JOYBUTTONUP,
                JOYBALLMOTION,
                JOYHATMOTION,
            ]:
                self.check_joystick_event(_event)

    @staticmethod
    @log_trace(Levels.DEBUG)
    def check_quit_event(event_to_handle: event.Event) -> None:
        """check_quit_event

        Checks if the event passed to it is a quit event and if so quits the game.

        Args:
            event_to_handle (event.Event): the event to check.
        """
        #  Check event and quit if neeed

        if event_to_handle.type == QUIT:
            sys.exit()

    @log_trace(Levels.DEBUG)
    def update_state(self, new_state: State) -> None:
        """update_state

        Sets the new game state.

        Args:
            new_state (State): the new game state.
        """
        #  Set new game state.

        self._current_state = new_state

    @log_trace(Levels.DEBUG)
    def check_key_event(self, event_to_handle: event.Event) -> None:
        """check_key_event

        Calls the key event handler for the current game state.

        Args:
            event_to_handle (event.Event): the event to handle.
        """
        self._current_state.handle_key_event(event_to_handle)

    @log_trace(Levels.DEBUG)
    def check_mouse_event(self, event_to_handle: event.Event) -> None:
        """check_mouse_event

        Calls the mouse event handler for the current game state.

        Args:
            event_to_handle (event.Event): the event to handle.
        """
        self._current_state.handle_mouse_event(event_to_handle)

    @log_trace(Levels.DEBUG)
    def check_joystick_event(self, event_to_handle: event.Event) -> None:
        """check_joystick_event

        Calls the joystick event handler for the current game state.

        Args:
            event_to_handle (event.Event): the event to handle.
        """
        self._current_state.handle_joystick_event(event_to_handle)
