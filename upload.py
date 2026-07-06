import requests

verse_text = "Genesis 1:2 - Now the earth was formless and empty, darkness was over the surface of the deep, and the Spirit of God was hovering over the waters."
token = "EAAge1NqZBgGQBR0qShAdAfZBenXyW6FqcZBN41vZCPqJR0YqKtVhrwErcJ5SwVBiYACtK2srz3lxZA2cWJfKQhZBW1qZCoWFJTNYLKZCntLy3rhZCpYZBkhCZBKglVW9TSTomJ1qUMbzonYgQZA4D66AZAwpWBmWjOMyxtyhQObPVDmZBeOaNJAnMRqGFEp90rnVfeKXmQ6XBeaKdGugu06Id5IKpQdZAHZAdE37zip9imfAdGqKZCZAaCzu0e4KraZBEIi"
def post_video(page_id,access_token, video_path,caption):
    url = f"https://graph.facebook.com/v25.0/1213205911872644/videos"

    files = {
        "source": open("output/final_video.mp4","rb")
    }
    data = {
        "description": verse_text,
        "access_token": token
    }

    r = requests.post(url, files=files,data=data)
    return r.json()


page_id = "1213205911872644"
access_token = token
video_path = "output/final_video.mp4"
caption = verse_text

post_video(page_id=page_id,access_token=access_token,video_path=video_path,caption=caption)

print("Uploading success!")