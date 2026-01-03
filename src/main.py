import tkinter as tk
from tkinter import filedialog, messagebox
import threading
from converter import YtConverter
import os

class ConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube to MP3 Converter")
        self.root.geometry("500x250")
        self.root.resizable(False, False)

        self.converter = YtConverter()
        self.output_folder = os.getcwd()

        self._build_ui()

    def _build_ui(self):
        # URL Input
        tk.Label(self.root, text="YouTube URL:").pack(pady=5)
        self.url_entry = tk.Entry(self.root, width=50)
        self.url_entry.pack(pady=5)

        # Output Folder Selection
        folder_frame = tk.Frame(self.root)
        folder_frame.pack(pady=10)
        
        self.folder_label = tk.Label(folder_frame, text=f"Output: {self.output_folder}", wraplength=350)
        self.folder_label.pack(side=tk.LEFT, padx=5)
        
        tk.Button(folder_frame, text="Browse", command=self.select_folder).pack(side=tk.LEFT)

        # Convert Button
        self.convert_btn = tk.Button(self.root, text="Convert to MP3", command=self.start_conversion, bg="#4CAF50", fg="white", font=("Arial", 12))
        self.convert_btn.pack(pady=20)

        # Status Label
        self.status_label = tk.Label(self.root, text="Ready", fg="blue")
        self.status_label.pack(pady=5)

    def select_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.output_folder = folder
            self.folder_label.config(text=f"Output: {self.output_folder}")

    def update_status(self, message):
        self.status_label.config(text=message)

    def start_conversion(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showerror("Error", "Please enter a YouTube URL")
            return

        self.convert_btn.config(state=tk.DISABLED)
        self.update_status("Starting...")

        # Run in thread to keep GUI responsive
        thread = threading.Thread(target=self.run_conversion, args=(url,))
        thread.start()

    def run_conversion(self, url):
        def callback(msg):
            # Schedule UI update on main thread
            self.root.after(0, self.update_status, msg)

        success, result = self.converter.convert(url, self.output_folder, callback)
        
        # Final status update
        if success:
            self.root.after(0, self.update_status, "Conversion Completed Successfully!")
            self.root.after(0, lambda: messagebox.showinfo("Success", "Video converted to MP3!"))
        else:
            self.root.after(0, self.update_status, "Error occurred")
            self.root.after(0, lambda: messagebox.showerror("Error", result))
        
        self.root.after(0, lambda: self.convert_btn.config(state=tk.NORMAL))

if __name__ == "__main__":
    root = tk.Tk()
    app = ConverterApp(root)
    root.mainloop()
