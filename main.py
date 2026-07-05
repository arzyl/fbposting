import os
import random
import requests
import textwrap

from moviepy import (
    VideoFileClip,
    AudioFileClip,
    ImageClip,
    TextClip,
    CompositeVideoClip,
    concatenate_videoclips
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

verse_text = input("What will we share today: " )

# -------------------------
# BACKGROUND
# -------------------------
if bg_path.lower().endswith((".jpg", ".png", ".jpeg")):
    video = ImageClip(bg_path).with_duration(audio.duration)
else:
    video = VideoFileClip(bg_path).subclipped(0, audio.duration)

video = video.resized(height=720)

# -------------------------
# TYPEWRITER EFFECT
# -------------------------
n_chars = len(verse_text)
char_duration = 0.10  # 🔥 adjust typing speed here

clips = []
padding_x = int(video.w * 0.10)  # 15% margin
padding_y = int(video.h * 0.10)

# typing animation
for i in range(1, n_chars + 1):
    txt = verse_text[:i]

    clip = TextClip(
        text=txt,
        font_size=60,
        color="white",
        stroke_color="black",
        stroke_width=3,
        method="caption",
        size=(video.w - padding_x, video.h),
        text_align="justify"
    ).with_duration(char_duration)

    clips.append(clip)

# -------------------------
# HOLD FINAL TEXT
# -------------------------
typing_duration = n_chars * char_duration
remaining_time = max(0, audio.duration - typing_duration)

final_clip = TextClip(
    text=verse_text,
    font_size=60,
    color="white",
    stroke_color="black",
    stroke_width=3,
    method="caption",
    size=(video.w - padding_x, video.h),
    text_align="justify"
).with_duration(remaining_time)

clips.append(final_clip)

# combine typing clips
txt_clip = concatenate_videoclips(clips).with_position(("center", "center"))

# -------------------------
# COMBINE VIDEO + AUDIO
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

def post_video(page_id,access_token, video_path,caption):
    url = f"https://graph.facebook.com/v25.0/1213205911872644/videos"

    files = {
        "source": open("output/final_video.mp4","rb")
    }
    data = {
        "description": "Genesis 1:1 - In the beginning God created the heaven and earth." ,
        "access_token": "EAAge1NqZBgGQBRwhfmjNfoZCLVTmZCVsS2UC4OhfdHmUqOgyLSKsTd3WmVZChvrcmrkAS4G32M2WeOiKc1hLSfcrLweW6tau0Wdng214PY9LBdFXqZBmr76i0vtCAJqKN0zfdIqKyBBPXZBm45JOuXePi0fm0ZBP6I7Yxq67NW1abY7f6z21M6qfpEGb2SvCMlfmrQyQ3nE1cn2MZBIZB3xSsE454y6U1gUgh7lrjZCCjz1VWy1Mkn4eVkK1gZD"
    }

    r = requests.post(url, files=files,data=data)
    return r.json()

page_id = "1213205911872644"
access_token = "EAAge1NqZBgGQBRwhfmjNfoZCLVTmZCVsS2UC4OhfdHmUqOgyLSKsTd3WmVZChvrcmrkAS4G32M2WeOiKc1hLSfcrLweW6tau0Wdng214PY9LBdFXqZBmr76i0vtCAJqKN0zfdIqKyBBPXZBm45JOuXePi0fm0ZBP6I7Yxq67NW1abY7f6z21M6qfpEGb2SvCMlfmrQyQ3nE1cn2MZBIZB3xSsE454y6U1gUgh7lrjZCCjz1VWy1Mkn4eVkK1gZD"
video_path = "output/final_video.mp4"
caption = "Genesis 1:1 - In the beginning God created the heaven and earth." 

post_video(page_id=page_id,access_token=access_token,video_path=video_path,caption=caption)