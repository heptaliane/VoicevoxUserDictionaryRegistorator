from typing import Protocol

from requests import post, put

from model import DictionaryWord


class VoicevoxCommunicator(Protocol):
    def add_word(self, word: DictionaryWord) -> str: ...

    def update_word(self, uuid: str, word: DictionaryWord): ...

    def synthesis(self, text: str, speaker_id: int) -> str: ...


class HttpVoicevoxCommunicator:
    def __init__(self, base_url: str):
        self._base_url = base_url

    def add_word(self, word: DictionaryWord) -> str:
        res = post(f"{self._base_url}/user_dict_word", params=word.to_dict())
        if res.status_code != 200:
            print(res.json())
            res.raise_for_status()
        return res.text

    def update_word(self, uuid: str, word: DictionaryWord):
        put(f"{self._base_url}/user_dict/{uuid}", params=word.to_dict())

    def synthesis(self, text: str, speaker_id: int) -> str:
        res = post(f"{self._base_url}/audio_query?text={text}&speaker={speaker_id}")
        if res.status_code != 200:
            res.raise_for_status()

        res = post(f"{self._base_url}/synthesis?speaker={speaker_id}", json=res.json())
        if res.status_code != 200:
            print(res.json())
            res.raise_for_status()

        return res.content
