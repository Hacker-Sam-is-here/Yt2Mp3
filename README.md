# YouTube to MP3 Converter

A simple desktop application to convert YouTube videos to MP3 format using `yt-dlp` and `tkinter`.

## Features
- Convert YouTube videos to high-quality MP3.
- Simple and easy-to-use GUI.
- Selectable output directory.
- Standalone executable available.

## Requirements
- Python 3.x
- FFmpeg (must be installed and added to system PATH)

## Installation

1. Clone the repository or download the source code.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate the virtual environment:
   - Windows: `.\venv\Scripts\Activate.ps1`
   - Linux/Mac: `source venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running from Source
```bash
python src/main.py
```

### Running the Executable
If you have built the executable, simply run:
```bash
./dist/YouTubeConverter.exe
```

1. Enter the YouTube URL.
2. Choose the output folder.
3. Click "Convert".

## Building the Executable
To build the standalone EXE yourself:
```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name "YouTubeConverter" src/main.py
```

## License
MIT
