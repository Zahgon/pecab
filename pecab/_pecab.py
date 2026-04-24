from functools import lru_cache
from typing import Optional, List

from pecab._postprocessor import Postprocessor
from pecab._tokenizer import Tokenizer
from pecab._utils._consts import Type, Tokenization


class PeCab:
    def __init__(
        self, user_dict: Optional[List[str]] = None, split_compound: bool = False
    ):
        self.tokenizer = Tokenizer(user_dict, split_compound)
        self.postprocessor = Postprocessor()

    @lru_cache(maxsize=5000)
    def _tokenize(self, text: str):
        pass

    def morphs(self, text: str, drop_space: bool = True):
        pass

    def pos(self, text: str, drop_space: bool = True):
        pass

    def nouns(self, text: str, drop_space: bool = True):
        pass
