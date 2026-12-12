from dataclasses import asdict, dataclass, field
from enum import StrEnum


@dataclass(kw_only=True)
class DictionaryWord:
    surface: str
    pronunciation: str
    accent_type: int
    word_type: StrEnum
    priority: int

    def to_dict(self) -> dict:
        data = asdict(self)
        data["word_type"] = data["word_type"].value
        return data


class WordType(StrEnum):
    PROPER_NOUN = "PROPER_NOUN"
    COMMON_NOUN = "COMMON_NOUN"
    VERB = "VERB"
    ADJECTIVE = "ADJECTIVE"
    SUFFIX = "SUFFIX"


@dataclass(kw_only=True, frozen=True)
class Config:
    voicevox_host: str = field(default="localhost")
    voicevox_port: int = field(default=50021)
