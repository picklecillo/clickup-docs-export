import os


def setup_dir(path):
    print(f"setup_dir: {path}")
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)
