"""Extract MP3 audio from .webm lectures in videos/ into audios/."""
from pathlib import Path
import re
import subprocess

VIDEO_DIR = Path('videos')
AUDIO_DIR = Path('audios')


def main():
    if not VIDEO_DIR.is_dir():
        raise SystemExit('Create a videos/ folder and add .webm lectures first.')
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    for video in sorted(VIDEO_DIR.iterdir()):
        if not video.is_file() or video.suffix.lower() != '.webm':
            continue
        match = re.search(r'#(\d+)', video.stem)
        number = match.group(1) if match else 'unknown'
        title = video.stem.split('|')[0].split('｜')[0].strip()
        title = re.sub(r'[^\w .-]', '', title).strip().replace('_', '-') or 'lecture'
        output = AUDIO_DIR / f'{number}_{title}.mp3'
        print(f'Extracting {video.name} -> {output}')
        subprocess.run(['ffmpeg', '-n', '-i', str(video), '-vn', str(output)], check=True)


if __name__ == '__main__':
    main()
