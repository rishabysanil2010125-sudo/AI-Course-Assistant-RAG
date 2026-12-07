# AI Course Assistant using RAG

A local retrieval-augmented generation (RAG) assistant that searches web-development lecture transcripts and answers questions with relevant video titles and timestamps.

## Tech stack
Python, FFmpeg, OpenAI Whisper (`large-v2`), Ollama (`bge-m3` embeddings and `llama3.2` generation), pandas, scikit-learn and joblib.

## Setup
1. Install Python, FFmpeg and Ollama; ensure FFmpeg is available on your PATH and Ollama is running.
2. Install dependencies: `pip install -r requirements.txt`.
3. Download Ollama models: `ollama pull bge-m3` and `ollama pull llama3.2`.
4. Create `videos/` and place your `.webm` lecture files there. File names containing `#<number>` are used to identify the lecture number.
5. Run `python process_video.py` to extract MP3 files into `audios/`.
6. Create `jsons/` and run `python create_chunks.py` to transcribe the audio. The Whisper model downloads on first use; this may require substantial disk space and memory.
7. Run `python read_chunks.py` to generate `embeddings.joblib`.
8. Run `python process_incoming.py` to ask a question.

**Important:** Both embedding scripts use `bge-m3`. Rebuild `embeddings.joblib` if it was created with another model. Only load joblib files you trust. Course videos, audio, transcripts and generated embeddings are excluded from Git by default.

## Pipeline
Video -> FFmpeg audio -> Whisper transcript segments -> Ollama embeddings -> cosine similarity top 5 -> Llama 3.2 answer with video timestamps.

## Notes
The app currently runs in a terminal and processes one question per invocation. Transcription in `create_chunks.py` uses Hindi input and English translation; change those settings if your lectures use another language.
