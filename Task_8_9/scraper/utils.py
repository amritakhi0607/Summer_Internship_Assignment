import os


def create_folder(keyword):

    folder_name = keyword.lower().replace(" ", "_")

    path = f"data/videos/{folder_name}"

    os.makedirs(path, exist_ok=True)

    return path