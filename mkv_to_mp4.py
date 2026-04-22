import os
import subprocess

# Define input and output folders
input_folder = "mkv"
output_folder = "mp4"

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Loop through MKV files in the input folder
for filename in os.listdir(input_folder):
    if filename.endswith(".mkv"):
        mkv_path = os.path.join(input_folder, filename)
        mp4_filename = os.path.splitext(filename)[0] + ".mp4"
        mp4_path = os.path.join(output_folder, mp4_filename)
        
        print(f"🔁 Converting: {filename} → {mp4_filename}")
        
        # ffmpeg command to convert without re-encoding
        cmd = [
            "ffmpeg",
            "-i", mkv_path,
            "-c", "copy",
            mp4_path
        ]
        
        try:
            subprocess.run(cmd, check=True)
            print(f"✅ Saved: {mp4_path}\n")
        except subprocess.CalledProcessError:
            print(f"❌ Error converting: {filename}\n")
