import requests
import os


def download_media(media_url, folder, filename):

    if media_url == "Not Found":
        return

    try:

        response = requests.get(media_url)

        path = os.path.join(folder, filename)

        with open(path, "wb") as f:

            f.write(response.content)

    except Exception as e:

        print("Download Error:", e)