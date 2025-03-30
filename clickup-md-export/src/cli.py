from commands import export as export_command
from settings.config import Config


def export(**kwargs):
    config = Config(**kwargs)
    export_command(config=config)


if __name__ == "__main__":
    export()
