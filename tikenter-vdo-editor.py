import tkinter as tk
from tkinter import filedialog, messagebox
from moviepy.editor import VideoFileClip, concatenate_videoclips, AudioFileClip
import os

video_clips = []

def add_video():
    file_path = filedialog.askopenfilename(filetypes=[("Video Files", "*.mp4 *.mkv *.avi *.mov")])
    if file_path:
        video_clips.append(file_path)
        listbox_videos.insert(tk.END, os.path.basename(file_path))

def add_audio():
    file_path = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav")])
    if file_path:
        entry_audio.delete(0, tk.END)
        entry_audio.insert(0, file_path)

def create_final_video():
    if not video_clips:
        messagebox.showerror("Error", "No video clips added.")
        return

    # Load all video clips
    try:
        clips = []
        for v in video_clips:
            clip = VideoFileClip(v)
            if var_mute.get():
                clip = clip.without_audio()
            clips.append(clip)

        final_clip = concatenate_videoclips(clips)

        # Add voiceover if selected
        audio_path = entry_audio.get()
        if audio_path and os.path.exists(audio_path):
            audio_clip = AudioFileClip(audio_path)
            final_clip = final_clip.set_audio(audio_clip)

        output_path = "final_output.mp4"
        final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac")

        messagebox.showinfo("Success", f"Video saved as {output_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to create video: {e}")

# GUI setup
root = tk.Tk()
root.title("Simple Video Editor with Voice")

tk.Label(root, text="Added Videos:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
listbox_videos = tk.Listbox(root, width=40, height=6)
listbox_videos.grid(row=1, column=0, columnspan=2, padx=10)

btn_add_video = tk.Button(root, text="Add Video", command=add_video)
btn_add_video.grid(row=2, column=0, pady=5)

var_mute = tk.IntVar()
chk_mute = tk.Checkbutton(root, text="Mute Original Audio", variable=var_mute)
chk_mute.grid(row=2, column=1, pady=5)

tk.Label(root, text="Add Voiceover (optional):").grid(row=3, column=0, padx=10, pady=5, sticky="w")
entry_audio = tk.Entry(root, width=40)
entry_audio.grid(row=4, column=0, padx=10)
btn_audio = tk.Button(root, text="Browse", command=add_audio)
btn_audio.grid(row=4, column=1, padx=5)

btn_create = tk.Button(root, text="Create Final Video", command=create_final_video, bg="green", fg="white")
btn_create.grid(row=5, column=0, columnspan=2, pady=20)

root.mainloop()
