import requests

verse_text = input("Description: ")
token = "EAAge1NqZBgGQBR0UTou3O4tPijb543nlvlDHL4MMBryzWfh47Lj0Bz6X4g0c8in52Lli1gmXLIZAPYU6s0LwyejGUoVhJg05aHY2aBLCZBbkh6iDNtE702CjoEZCpe9CGSshzmBuNMtoj9ZA2OLWZBc9WKv7D8dSWAtkFbRhT3DuC6ZBs6sgpfdqM19DouOesUzMHyZCtiPUK6dZASJ0g2ZBZAc8Rz3"
def post_video(page_id,access_token, video_path,caption):
    url = f"https://graph.facebook.com/v25.0/1213205911872644/videos"

    files = {
        "source": open("output/final_video.mp4","rb")
    }
    data = {
        "description": verse_text,
        "access_token": token,
    }

    r = requests.post(url, files=files,data=data)
    return r.json()


page_id = "1213205911872644"
access_token = token
video_path = "output/final_video.mp4"
caption = verse_text

post_video(page_id=page_id,access_token=access_token,video_path=video_path,caption=caption)

print("Uploading success!")