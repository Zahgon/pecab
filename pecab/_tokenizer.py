import ast
import os
import sys
from functools import lru_cache
from typing import List, Optional

import numpy as np
import pyarrow as pa
import unicodedata

from pecab._datrie import DoubleArrayTrie
from pecab._utils._unknown import UNK
from pecab._tokens import DictionaryToken, TokenAttributes, DecompoundToken
from pecab._user_dict import UserDictionary
from pecab._utils._char_definition import CharacterDefinition, character_category_map
from pecab._utils._char_unicode import SPACE_SEPARATOR, NON_SPACING_MARK, is_punctuation
from pecab._utils._consts import Pos, Tokenization, Type

PATH = os.path.dirname(__file__)


class Tokenizer:
    def __init__(self, user_dict: Optional[List[str]], split_compound: bool):
        self.buffer = Tokenizer.Buffer()
        self.split_compound = split_compound
        self.character_definition = CharacterDefinition()
        self.known_dict = DoubleArrayTrie.from_files(
            arrays=self.load_arrow("arrays.arrow"),
            words=self.load_arrow("words.arrow"),
        )
        self.conn_costs = np.memmap(
            os.path.join(PATH, "_resources", "matrix.npy"),
            mode="r",
            dtype="int16",
            shape=Tokenization.CONN_SHAPE,
        )
        self.unknown_dict = UNK
        self.user_dict = (
            UserDictionary(self.character_definition, user_dict)
            if user_dict is not None
            else None
        )
        self.reset_state()

    @staticmethod
    @lru_cache(maxsize=2)
    def load_arrow(filename):
        pass

    @lru_cache(maxsize=5000)
    def create_entries(self, surface):
        pass

    def reset_state(self):
        pass

    def set_input(self, text: str):
        pass

    class Buffer:
        def set(self, text):
            pass

        def get(self, pos):
            pass

        def slice_get(self, start_pos, end_pos):
            pass

    class Position:
        def __init__(self):
            self.pos = 0
            self.count = 0
            self.costs = []
            self.last_right_id = []
            self.back_pos = []
            self.back_word_pos = []
            self.back_index = []
            self.back_id = []
            self.back_dict_type = []
            self.back_pos_type = []
            self.morphemes = []
            self.back_pos_tag = []

        def add(
            self,
            cost,
            last_right_id,
            back_pos,
            back_rpos,
            back_index,
            back_id,
            back_dict_type,
            back_pos_type,
            morphemes,
            back_pos_tag,
        ):
            pass

        def reset(self):
            pass

    class WrappedPositionArray:
        def __init__(self):
            self.positions = [
                Tokenizer.Position(),
                Tokenizer.Position(),
                Tokenizer.Position(),
                Tokenizer.Position(),
            ]

            self.next_write = 0
            self.next_pos = 0
            self.count = 0

        def reset(self):
            pass

        def get(self, pos):
            pass

        def get_nextpos(self):
            pass

        def in_bounds(self, pos):
            pass

        def get_index(self, pos):
            pass

    @staticmethod
    def compute_space_penalty(left_pos, num_spaces):
        pass

    def add(self, surface, data_dict, from_pos_data, word_pos, end_pos, type_):
        pass

    def increment_token(self):
        pass

    def parse(self):
        pass

    def backtrace(self, end_pos_data, from_idx):
        pass
