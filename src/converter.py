import os
import yt_dlp

class YtConverter:
    def __init__(self):
        pass

    def convert(self, url, output_folder, progress_callback=None):
        """
        Downloads and converts a YouTube video to MP3.

        Args:
            url (str): The YouTube URL.
            output_folder (str): The directory to save the MP3.
            progress_callback (func, optional): Function to call with status updates.
        """
        
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': os.path.join(output_folder, '%(title)s.%(ext)s'),
            'quiet': True,
            'no_warnings': True,
        }

        if progress_callback:
            def hook(d):
                if d['status'] == 'downloading':
                    p = d.get('_percent_str', '0%').replace('%','')
                    progress_callback(f"Downloading: {p}%")
                elif d['status'] == 'finished':
                    progress_callback("Conversion in progress...")
            
            ydl_opts['progress_hooks'] = [hook]

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            if progress_callback:
                progress_callback("Finished!")
            return True, "Download complete"
        except Exception as e:
            return False, str(e)

if __name__ == "__main__":
    # Test
    c = YtConverter()
    # c.convert("https://www.youtube.com/watch?v=dQw4w9WgXcQ", ".")
