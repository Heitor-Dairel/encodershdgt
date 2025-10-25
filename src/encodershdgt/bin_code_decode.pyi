from typing import Optional


class BinCodeDecode:

    _cache_binary: dict[int, str]
    _cache_text: dict[str, int]

    value: str

    def __init__(self, value: str) -> None: ...
    @staticmethod
    def _str_verifi_val(value: str) -> str: ...
    @staticmethod
    def _bin_verifi_val(value: str) -> bool: ...
    def tobin(self) -> Optional[str]: ...
    def totxt(self) -> Optional[str]: ...
