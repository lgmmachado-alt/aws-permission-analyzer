from __future__ import annotations


class Debug:

    enabled = False

    @classmethod
    def log(cls, *args):

        if cls.enabled:
            print(*args)
