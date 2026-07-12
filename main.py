import os
import random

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
# USER INPUT
# -------------------------
verse_author = input("Verse Author (e.g. John 3:16): ")

input_verse = input("What will we share today: ")
verse_text = input_verse.replace("\\n", "\n")

# -------------------------
# BACKGROUND
# -------------------------
if bg_path.lower().endswith((".jpg", ".png", ".jpeg")):
    video = ImageClip(bg_path).with_duration(audio.duration)
else:
    video = VideoFileClip(bg_path).subclipped(0, audio.duration)

video = video.resized(height=720)

# -------------------------
# SETTINGS
# -------------------------
char_duration = 0.10  # Typing speed

padding_x = int(video.w * 0.12)

# -------------------------
# TYPEWRITER EFFECT
# -------------------------
clips = []

for i in range(1, len(verse_text) + 1):
    txt = verse_text[:i]

    clip = TextClip(
        text=txt,
        font_size=60,
        color="white",
        stroke_color="black",
        stroke_width=3,
        method="caption",
        size=(video.w - padding_x, video.h),
        text_align="center"
    ).with_duration(char_duration)

    clips.append(clip)

typing_duration = len(verse_text) * char_duration
remaining_time = max(0, audio.duration - typing_duration)

final_text = TextClip(
    text=verse_text,
    font_size=60,
    color="white",
    stroke_color="black",
    stroke_width=3,
    method="caption",
    size=(video.w - padding_x, video.h),
    text_align="center"
).with_duration(remaining_time)

clips.append(final_text)

# Verse typing clip
txt_clip = (
    concatenate_videoclips(clips)
    .with_position(("center", "center"))
)

# -------------------------
# VERSE AUTHOR
# -------------------------
author_clip = (
    TextClip(
        text=verse_author,
        font_size=50,
        color="yellow",
        stroke_color="black",
        stroke_width=2,
        method="caption",
        size=(video.w - padding_x, 80),
        text_align="center"
    )
    .with_duration(audio.duration)
    .with_position(("center", video.h // 3 - 110))
)

# -------------------------
# COMBINE
# -------------------------
final = CompositeVideoClip([
    video,
    author_clip,
    txt_clip
]).with_audio(audio)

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