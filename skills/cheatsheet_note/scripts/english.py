"""Validate visible note text before either exporter formats it."""
import re

HAN = re.compile(r"[\u3400-\u9fff\uf900-\ufaff\U00020000-\U000323af]")


def check_english(text, field):
    if HAN.search(text):
        raise ValueError(f"{field} contains Chinese text. Supply the English wording once.")
