from pecab._tokenizer import Type
from pecab._tokens import TokenAttributes
from pecab._utils._consts import Pos


class Postprocessor:
    @staticmethod
    def _init_unk_token_attribute(terms, offsets):
        pass

    @staticmethod
    def _merge_token_attribute(source, target):
        pass

    def relax_long_unk(self, tkn_attr_obj, tokenizer):
        pass
