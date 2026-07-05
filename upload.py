import requests

def post_video(page_id,access_token, video_path,caption):
    url = f"https://graph.facebook.com/v25.0/1213205911872644/videos"

    files = {
        "source": open("output/final_video.mp4","rb")
    }
    data = {
        "description": "This is test upload from API",
        "access_token": "EAAge1NqZBgGQBRxJ4alYCqpcKSEi9zaPpkJbG9z6ZCs9ZCE7BdhE4tW6sKJhrJiNXWafCOApt4BCRmgban64Y9xxCW1Ei6V3PSMm1Ug1hodetoBQZBS0CVDKZCKVBJEPHnmDaRD0nxz4o6uQBKwNEOOqOsLFtEPzK91D0bznZC8DNwXBTMcOl1B2XyllYo7upfCedDnj0SRRzRIwKjXGwPTgQvOvia25NZAUObCO6Xo4a8A0bZAGZAD219m98"
    }

    r = requests.post(url, files=files,data=data)
    return r.json()


page_id = "1213205911872644"
access_token = "EAAge1NqZBgGQBRxJ4alYCqpcKSEi9zaPpkJbG9z6ZCs9ZCE7BdhE4tW6sKJhrJiNXWafCOApt4BCRmgban64Y9xxCW1Ei6V3PSMm1Ug1hodetoBQZBS0CVDKZCKVBJEPHnmDaRD0nxz4o6uQBKwNEOOqOsLFtEPzK91D0bznZC8DNwXBTMcOl1B2XyllYo7upfCedDnj0SRRzRIwKjXGwPTgQvOvia25NZAUObCO6Xo4a8A0bZAGZAD219m98"
video_path = "output/final_video.mp4"
caption = "Genesis 1:1 - In the beginning God created the heaven and earth."

post_video(page_id=page_id,access_token=access_token,video_path=video_path,caption=caption)

print("Uploading success!")