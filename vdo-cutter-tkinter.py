import tkinter as tk
from tkinter import filedialog, messagebox
from moviepy.video.io.VideoFileClip import VideoFileClip
import os

def browse_file():
    filepath = filedialog.askopenfilename(
        filetypes=[("Video files", "*.mp4 *.mkv *.avi *.mov")]
    )
    if filepath:
        entry_file.delete(0, tk.END)
        entry_file.insert(0, filepath)

def cut_video():
    video_path = entry_file.get()
    start_time = entry_start.get()
    end_time = entry_end.get()

    if not os.path.exists(video_path):
        messagebox.showerror("Error", "Video file not found.")
        return

    try:
        start = float(start_time)
        end = float(end_time)
        if end <= start:
            raise ValueError("End time must be greater than start time.")
    except ValueError as e:
        messagebox.showerror("Invalid Input", str(e))
        return

    try:
        clip = VideoFileClip(video_path).subclip(start, end)
        base = os.path.splitext(os.path.basename(video_path))[0]
        output_path = f"{base}_cut.mp4"
        clip.write_videofile(output_path, codec="libx264")
        messagebox.showinfo("Success", f"Video saved as {output_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to cut video: {str(e)}")

# GUI setup
root = tk.Tk()
root.title("Video Cutter - Tkinter")

tk.Label(root, text="Select Video File:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
entry_file = tk.Entry(root, width=40)
entry_file.grid(row=0, column=1, padx=5, pady=5)
btn_browse = tk.Button(root, text="Browse", command=browse_file)
btn_browse.grid(row=0, column=2, padx=5, pady=5)

tk.Label(root, text="Start Time (in seconds):").grid(row=1, column=0, padx=10, pady=5, sticky="w")
entry_start = tk.Entry(root)
entry_start.grid(row=1, column=1, padx=5, pady=5)

tk.Label(root, text="End Time (in seconds):").grid(row=2, column=0, padx=10, pady=5, sticky="w")
entry_end = tk.Entry(root)
entry_end.grid(row=2, column=1, padx=5, pady=5)

btn_cut = tk.Button(root, text="Cut Video", command=cut_video, bg="green", fg="white")
btn_cut.grid(row=3, column=1, pady=15)

root.mainloop()
