import os
import random
import requests

from moviepy import (
    VideoFileClip,
    AudioFileClip,
    ImageClip,
    TextClip,
    CompositeVideoClip
)

# -------------------------
# FOLDERS
# -------------------------
songs_folder = "songs"
backgrounds_folder = "backgrounds"
output_folder = "output"

os.makedirs(output_folder, exist_ok=True)

# -------------------------
# RANDOM FILES
# -------------------------
song_path = os.path.join(songs_folder, random.choice(os.listdir(songs_folder)))
bg_path = os.path.join(backgrounds_folder, random.choice(os.listdir(backgrounds_folder)))

audio = AudioFileClip(song_path)

# -------------------------
# VERSE TEXT
# -------------------------
verses = [
    "John 3:16 - For God so loved the world.",
    "Psalm 23:1 - The Lord is my shepherd.",
    "Philippians 4:13 - I can do all things through Christ.",
    "Proverbs 3:5 - Trust in the Lord with all your heart."
]

verse_text = random.choice(verses)

# -------------------------
# BACKGROUND
# -------------------------
if bg_path.lower().endswith((".jpg", ".png", ".jpeg")):
    video = ImageClip(bg_path).with_duration(audio.duration)
else:
    video = VideoFileClip(bg_path).subclipped(0, audio.duration)

video = video.resized(height=720)

# -------------------------
# STATIC CENTERED TEXT (SAFE)
# -------------------------
# txt_clip = TextClip(
#     text=verse_text,
#     font_size=75,
#     color="white",
#     stroke_color="black",
#     stroke_width=3,
#     method="caption",
#     size=(video.w - 100, 300)
# ).with_duration(audio.duration)

# txt_clip = txt_clip.with_position(("center", "center"))
import numpy as np
from moviepy import concatenate_videoclips

# -------------------------
# TYPEWRITER EFFECT
# -------------------------
duration = audio.duration
n_chars = len(verse_text)

def make_frame(i):
    # how many characters to show at time i
    chars_to_show = int((i / duration) * n_chars)
    return verse_text[:chars_to_show]

clips = []

for i in range(n_chars + 1):
    txt = verse_text[:i]

    clip = TextClip(
        text=txt,
        font_size=75,
        color="white",
        stroke_color="black",
        stroke_width=3,
        method="caption",
        size=(video.w - 100, 300)
    ).with_duration(duration / n_chars)

    clips.append(clip)

txt_clip = concatenate_videoclips(clips).with_position(("center", video.h * 0.23))

# -------------------------
# COMBINE
# -------------------------
final = CompositeVideoClip([video, txt_clip]).with_audio(audio)

# -------------------------
# OUTPUT
# -------------------------
output_path = os.path.join(output_folder, "final_video.mp4")

final.write_videofile(
    output_path,
    fps=24,
    codec="libx264",
    audio_codec="aac"
)

print("Video Created:", output_path)
final.close()


def post_video(page_id,access_token, video_path,caption):
    url = f"https://graph.facebook.com/v25.0/1213205911872644/videos"

    files = {
        "source": open("output/final_video.mp4","rb")
    }
    data = {
        "description": "This is test upload from API",
        "access_token": "EAAge1NqZBgGQBRwhfmjNfoZCLVTmZCVsS2UC4OhfdHmUqOgyLSKsTd3WmVZChvrcmrkAS4G32M2WeOiKc1hLSfcrLweW6tau0Wdng214PY9LBdFXqZBmr76i0vtCAJqKN0zfdIqKyBBPXZBm45JOuXePi0fm0ZBP6I7Yxq67NW1abY7f6z21M6qfpEGb2SvCMlfmrQyQ3nE1cn2MZBIZB3xSsE454y6U1gUgh7lrjZCCjz1VWy1Mkn4eVkK1gZD"
    }

    r = requests.post(url, files=files,data=data)
    return r.json()

page_id = "1213205911872644"
access_token = "EAAge1NqZBgGQBRwhfmjNfoZCLVTmZCVsS2UC4OhfdHmUqOgyLSKsTd3WmVZChvrcmrkAS4G32M2WeOiKc1hLSfcrLweW6tau0Wdng214PY9LBdFXqZBmr76i0vtCAJqKN0zfdIqKyBBPXZBm45JOuXePi0fm0ZBP6I7Yxq67NW1abY7f6z21M6qfpEGb2SvCMlfmrQyQ3nE1cn2MZBIZB3xSsE454y6U1gUgh7lrjZCCjz1VWy1Mkn4eVkK1gZD"
video_path = "output/final_video.mp4"
caption = "This is test API Upload"

post_video(page_id=page_id,access_token=access_token,video_path=video_path,caption=caption)