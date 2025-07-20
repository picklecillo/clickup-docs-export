import os


def ensure_path_dirs_exist(path):
    # TODO: log
    # print(f"ensure_path_dirs_exist: {path}")
    if not os.path.exists(path):
        try:
            os.makedirs(path, exist_ok=True)
        except FileNotFoundError:
            import ipdb; ipdb.set_trace()  # breakpoint e3d3f545 //
