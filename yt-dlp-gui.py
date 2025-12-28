import tkinter as tk
import threading
from yt_dlp import YoutubeDL


class YTDLPGUI:
    def __init__(self, master):
        self.master = master
        master.title("YT-DLP GUI")

        self.label = tk.Label(master, text="Enter video URL:")
        self.label.pack(pady=5)

        self.url_entry = tk.Entry(master, width=50)
        self.url_entry.pack(pady=5)

        self.download_button = tk.Button(
            master, text="Download", command=self.start_download
        )
        self.download_button.pack(pady=5)

        self.status_label = tk.Label(master, text="")
        self.status_label.pack(pady=5)

        self.quit_button = tk.Button(master, text="Quit", command=master.quit)

    def start_download(self):
        threading.Thread(target=self.download_video, daemon=True).start()

    def download_video(self):
        url = self.url_entry.get()
        if not url:
            self.status_label.config(text="Please enter a valid URL.")
            return

        self.status_label.config(text="Downloading...")

        ydl_opts = {
            "outtmpl": "%(title)s.%(ext)s",
            # Uncomment if needed:
            # "ffmpeg_location": "./ffmpeg.exe",
        }

        try:
            with YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            self.status_label.config(text="Download complete!")
            self.quit_button.pack()
        except Exception as e:
            self.status_label.config(text=f"Error: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    gui = YTDLPGUI(root)
    root.mainloop()
import tkinter as tk
import threading
from yt_dlp import YoutubeDL


class YTDLPGUI:
    def __init__(self, master):
        self.master = master
        master.title("YT-DLP GUI")

        self.label = tk.Label(master, text="Enter video URL:")
        self.label.pack(pady=5)

        self.url_entry = tk.Entry(master, width=50)
        self.url_entry.pack(pady=5)

        self.download_button = tk.Button(
            master, text="Download", command=self.start_download
        )
        self.download_button.pack(pady=5)

        self.status_label = tk.Label(master, text="")
        self.status_label.pack(pady=5)

        self.quit_button = tk.Button(master, text="Quit", command=master.quit)

    def start_download(self):
        threading.Thread(target=self.download_video, daemon=True).start()

    def download_video(self):
        url = self.url_entry.get()
        if not url:
            self.status_label.config(text="Please enter a valid URL.")
            return

        self.status_label.config(text="Downloading...")

        ydl_opts = {
            "outtmpl": "%(title)s.%(ext)s",
            # Uncomment if needed:
            # "ffmpeg_location": "./ffmpeg.exe",
        }

        try:
            with YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            self.status_label.config(text="Download complete!")
            self.quit_button.pack()
        except Exception as e:
            self.status_label.config(text=f"Error: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    gui = YTDLPGUI(root)
    root.mainloop()
