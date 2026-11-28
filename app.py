"""A console list, written the way mitmproxy's flow list is."""

import idna
from pygments.lexers import get_lexer_by_name
import urwid


class Walker(urwid.ListWalker):
    def __init__(self) -> None:
        self.items: list[str] = []
        self.focus = 0

    def get_focus(self):
        return None, None

    def set_focus(self, position) -> None:
        self.focus = position


def host_label(host: str) -> str:
    return idna.encode(host).decode()


def lexer_name(language: str) -> str:
    return get_lexer_by_name(language).name


walker = Walker()
