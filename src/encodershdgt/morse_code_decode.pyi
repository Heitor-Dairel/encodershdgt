from typing import Final, TypedDict, Callable, Optional
from numpy.typing import NDArray
import numpy as np


class _DictMorse(TypedDict):
    FS: int
    FREQ: int
    VOLUME: float


class MorseCodeDecode:
    CONFIG_BEEP: Final[_DictMorse]
    TEXTMORSE: Final[dict[str, str]]
    MORSETEXT: Final[dict[str, str]]
    MORSESOUND: Final[dict[str, float]]
    _cache_morse: dict[tuple[str, float], NDArray[np.float32]]
    value: str
    BEEP_PLAY: Final[dict[str, Callable[[str, float], NDArray[np.float32]]]]

    def __init__(self, value: str) -> None: ...

    @staticmethod
    def _beep_create(
        freq: int = 1000, duration: float = 0.2, volume: float = 0.7
    ) -> NDArray[np.float32]: ...

    @staticmethod
    def _dot_or_dash(symbol: str, speed: float) -> NDArray[np.float32]: ...

    @staticmethod
    def _space_or_slash(symbol: str, speed: float) -> NDArray[np.float32]: ...

    @staticmethod
    def _beep_play(message: str, speed: float = 1.0) -> None: ...

    def tomorse(self, sound: bool = False, speed: float = 1.0) -> Optional[str]: ...

    def totext(self) -> Optional[str]: ...
