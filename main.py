import os

from src import model, view, voicevox


def load_config_from_env() -> model.Config:
    config = {}
    if voicevox_host := os.getenv("VOICEVOX_HOST"):
        config["voicevox_host"] = voicevox_host
    if voicevox_port := os.getenv("VOICEVOX_PORT"):
        config["voicevox_port"] = voicevox_port
    return model.Config(**config)


def main():
    config = load_config_from_env()

    url = f"http://{config.voicevox_host}:{config.voicevox_port}"
    vv = voicevox.HttpVoicevoxCommunicator(url)
    view.start(vv)


if __name__ == "__main__":
    main()
