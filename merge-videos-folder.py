from moviepy.editor import VideoFileClip, concatenate_videoclips
from moviepy.video.fx.all import fadein
import os
# intro or extro ke nam se folder me videos honi chaee he new folder khud hi create kar ga
# Load intro and extro once and standardize their settings
intro_clip_raw = VideoFileClip("INTRO.mp4")
extro_clip_raw = VideoFileClip("EXTRO.mp4")

# Set common resolution and fps (use intro video as standard)
target_size = intro_clip_raw.size
target_fps = intro_clip_raw.fps

intro_clip = intro_clip_raw.resize(target_size).set_fps(target_fps)
extro_clip = extro_clip_raw.resize(target_size).set_fps(target_fps)

# Folder containing videos to be merged with intro and extro
video_folder = "."
output_folder = "merged_videos"
os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(video_folder):
    if filename.endswith(".mp4") and filename not in ["INTRO.mp4", "EXTRO.mp4"]:
        print(f"Processing: {filename}")
        try:
            main_clip_raw = VideoFileClip(os.path.join(video_folder, filename))
            main_clip = main_clip_raw.resize(target_size).set_fps(target_fps)
            main_clip = fadein(main_clip, duration=2.5)  # Fade-in effect

            final_clip = concatenate_videoclips([intro_clip, main_clip, extro_clip])
            output_path = os.path.join(output_folder, filename)

            final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac")
            final_clip.close()
            main_clip.close()
            main_clip_raw.close()
        except Exception as e:
            print(f"Error processing {filename}: {e}")

intro_clip.close()
extro_clip.close()
