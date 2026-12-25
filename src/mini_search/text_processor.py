import re


class TextProcessor:
    """
    Normalize:remove white space,make all lowercase,remove punctuation
    Tokenize: split into tokens

    """

    @staticmethod
    def normalize(text: str):
        text_clean = text.strip()
        text_lower = text_clean.lower()
        text_remove_punct = re.sub(r"[^\w\s]", "", text_lower)
        return text_remove_punct

    @staticmethod
    def tokenize(text: str):
        tokens = text.split()
        return tokens

    @staticmethod
    def process(text: str):
        normalized = TextProcessor.normalize(text)
        tokenized = TextProcessor.tokenize(normalized)
        return tokenized
