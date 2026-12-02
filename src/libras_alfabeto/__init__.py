"""Alfabeto manual da Libras (Língua Brasileira de Sinais).

Pequena biblioteca sem dependências que expõe o alfabeto manual (datilológico)
da Libras: as 27 letras manuais, quais têm movimento e os pares de letras com
diferença mínima de forma de mão. Os dados vêm de ``data/alfabeto.json`` e
cada informação cita a sua fonte (veja ``SOURCES``).
"""

from __future__ import annotations

import json
import unicodedata
from dataclasses import dataclass
from importlib import resources
from typing import Dict, List, Tuple

__all__ = [
    "Letter",
    "MinimalPair",
    "Source",
    "LETTERS",
    "MINIMAL_PAIRS",
    "SOURCES",
    "get_letter",
    "is_letter",
    "letters_with_movement",
    "static_letters",
    "minimal_pairs_for",
    "spell",
]

__version__ = "0.1.0"


@dataclass(frozen=True)
class Letter:
    """Uma letra do alfabeto manual da Libras."""

    letter: str
    index: int
    has_movement: bool

    @property
    def is_static(self) -> bool:
        """Verdadeiro quando a letra é feita com a mão parada."""
        return not self.has_movement


@dataclass(frozen=True)
class MinimalPair:
    """Duas letras cuja forma de mão difere em um único traço."""

    letters: Tuple[str, str]
    feature: str
    description_pt: str
    description_en: str


@dataclass(frozen=True)
class Source:
    """Fonte citada pelo dataset."""

    id: str
    kind: str
    title: str
    publisher: str
    url: str
    used_for: str


def _load() -> dict:
    raw = resources.files(__package__).joinpath("data").joinpath("alfabeto.json").read_text(encoding="utf-8")
    return json.loads(raw)


_DATA = _load()

LETTERS: Tuple[Letter, ...] = tuple(
    Letter(letter=item["letter"], index=item["index"], has_movement=item["has_movement"])
    for item in sorted(_DATA["letters"], key=lambda item: item["index"])
)

MINIMAL_PAIRS: Tuple[MinimalPair, ...] = tuple(
    MinimalPair(
        letters=(item["letters"][0], item["letters"][1]),
        feature=item["feature"],
        description_pt=item["description_pt"],
        description_en=item["description_en"],
    )
    for item in _DATA["minimal_pairs"]
)

SOURCES: Tuple[Source, ...] = tuple(
    Source(
        id=item["id"],
        kind=item["kind"],
        title=item["title"],
        publisher=item["publisher"],
        url=item["url"],
        used_for=item["used_for"],
    )
    for item in _DATA["sources"]
)

_BY_LETTER: Dict[str, Letter] = {item.letter: item for item in LETTERS}


def _normalize(char: str) -> str:
    if not isinstance(char, str) or len(char) != 1:
        raise ValueError(f"esperava um único caractere, recebi {char!r}")
    return unicodedata.normalize("NFC", char).upper()


def is_letter(char: str) -> bool:
    """Diz se ``char`` é uma das 27 letras manuais (sem diferenciar maiúscula)."""
    try:
        return _normalize(char) in _BY_LETTER
    except ValueError:
        return False


def get_letter(char: str) -> Letter:
    """Devolve a :class:`Letter` de ``char``. Aceita minúscula e ``ç``.

    Levanta ``KeyError`` se o caractere não for uma letra manual.
    """
    key = _normalize(char)
    try:
        return _BY_LETTER[key]
    except KeyError:
        raise KeyError(f"{char!r} não é uma letra do alfabeto manual da Libras") from None


def letters_with_movement() -> List[Letter]:
    """As letras feitas com movimento (Ç, H, J, K, X, Y e Z)."""
    return [item for item in LETTERS if item.has_movement]


def static_letters() -> List[Letter]:
    """As letras feitas com a mão parada."""
    return [item for item in LETTERS if item.is_static]


def minimal_pairs_for(char: str) -> List[MinimalPair]:
    """Os pares de diferença mínima de que a letra participa (útil para exercícios)."""
    key = get_letter(char).letter
    return [pair for pair in MINIMAL_PAIRS if key in pair.letters]


def _strip_accent(char: str) -> str:
    if char == "Ç":
        return char
    decomposed = unicodedata.normalize("NFD", char)
    base = "".join(c for c in decomposed if unicodedata.category(c) != "Mn")
    return unicodedata.normalize("NFC", base)


def spell(text: str, *, strict: bool = True) -> List[List[Letter]]:
    """Divide ``text`` em palavras e cada palavra nas letras manuais a soletrar.

    Com ``strict=True`` (padrão), qualquer caractere fora das 27 letras levanta
    ``ValueError``. Com ``strict=False``, vogais acentuadas viram a letra sem
    acento (simplificação: o acento não é representado) e outros caracteres
    são ignorados. Espaços separam palavras.
    """
    words: List[List[Letter]] = []
    for word in text.split():
        spelled: List[Letter] = []
        for char in unicodedata.normalize("NFC", word).upper():
            if char in _BY_LETTER:
                spelled.append(_BY_LETTER[char])
            elif strict:
                raise ValueError(f"{char!r} não é uma letra do alfabeto manual da Libras")
            else:
                base = _strip_accent(char)
                if base in _BY_LETTER:
                    spelled.append(_BY_LETTER[base])
        if spelled:
            words.append(spelled)
    return words
