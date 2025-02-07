import os


def ensure_path_dirs_exist(path):
    # TODO: log
    print(f"ensure_path_dirs_exist: {path}")
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)
