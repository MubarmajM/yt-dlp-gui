# YT-DLP-GUI

import os
import tkinter as tk


class YTDLPGUI:
    def __init__(self, master):
        self.master = master
        master.title("YT-DLP GUI")

        self.label = tk.Label(master, text="Enter video URL:")
        self.label.pack()

        self.url_entry = tk.Entry(master, width=50)
        self.url_entry.pack()

        self.download_button = tk.Button(master, text="Download", command=self.download_video)
        self.download_button.pack()

        self.status_label = tk.Label(master, text="")
        self.status_label.pack()

        self.quit_button = tk.Button(master, text="Quit", command=master.quit)



    def download_video(self):
        url = self.url_entry.get()
        if url:
            self.status_label.config(text="Downloading...")
            os.system(f'yt-dlp "{url}"')
            self.status_label.config(text="Download complete!")
            self.quit_button.pack()
        else:
            self.status_label.config(text="Please enter a valid URL.")

if __name__ == "__main__":
    root = tk.Tk()
    gui = YTDLPGUI(root)
    root.mainloop()