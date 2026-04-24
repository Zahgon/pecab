# https://github.com/hyunwoongko/pydatrie
from typing import List, Any, Dict


class _Node:
    code: int = None
    depth: int = None
    left: int = None
    right: int = None

    def __str__(self):
        return f"Node(code={self.code}, depth={self.depth}, left={self.left}, right={self.right})"

    def __repr__(self):
        return self.__str__()


class DoubleArrayTrie:
    _unit_size: int = 8
    _check: List[int]
    _base: List[int]
    _used: List[bool]

    _size: int
    _alloc_size: int
    _key: List[str]
    _key_size: int
    _value: List[int]
    _value_names: List[str]
    _progress: int
    _next_check_pos: int
    _error: int

    def __init__(self, data: Dict[str, Any]):
        self._check = None
        self._base = None
        self._used = None
        self._key = None
        self._size = 0
        self._alloc_size = 0
        self._error = 0
        self._value_names = [
            "surface",
            "left_id",
            "right_id",
            "word_cost",
            "POS",
            "POS_type",
            "morphemes",
        ]

        if data is not None and isinstance(data, dict):
            if len(data) > 0:
                self._build(data)
        else:
            raise ValueError("constructor param `data` is not a dictionary.")

        del self._used
        del self._key

    def _build(self, dictionary: Dict[str, Any]) -> int:
        pass

    def _resize(self, new_size: int) -> int:
        pass

    def _fetch(self, parent: _Node, siblings: List[_Node]) -> int:
        pass

    def _insert(self, siblings: List[_Node]) -> int:
        pass

    def _exact_match_search(self, key: str):
        pass

    def _get_value_from_table(self, idx):
        pass

    def __getitem__(self, key: str):
        idx = self._exact_match_search(key)
        if idx >= 0:
            return self._get_value_from_table(idx)
        return None

    @classmethod
    def from_files(cls, arrays, words):
        pass
