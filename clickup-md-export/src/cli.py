from clickup.clickup_client import ClickupClient


def main():
    print("Hello from clickup_export!")

    # TODO: get workspaces?

    clickup_client = ClickupClient()

    clickup_client.export()


if __name__ == "__main__":
    main()
