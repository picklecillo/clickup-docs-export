from clickup_exporter.commands import export as export_command
from clickup_exporter.settings.config import Config


def export(**kwargs):
    config = Config(**kwargs)
    export_command(config=config)


if __name__ == "__main__":
    export()
