# 🎓 AI Course Assistant Using RAG

### Retrieval-Augmented Generation | Python | Whisper | Ollama | Llama 3.2 | NLP

## 📌 Project Overview

AI Course Assistant is a Retrieval-Augmented Generation (RAG) based application designed to help students efficiently navigate educational video content.

Instead of manually searching through lengthy tutorial videos, students can ask questions in natural language and receive AI-generated answers identifying relevant videos and timestamps.

The system processes video lectures, converts speech into text, generates vector embeddings, retrieves relevant content using semantic similarity, and generates contextual responses using a locally hosted Large Language Model (LLM).

The current implementation is designed for a web development video course.

## 🚀 Key Features

- **AI-Powered Question Answering:** Ask natural-language questions about course content.
- **Video Transcription:** Automatically converts lecture audio into text using OpenAI Whisper.
- **Semantic Search:** Retrieves relevant video segments using vector embeddings and cosine similarity.
- **RAG Architecture:** Combines retrieved lecture content with LLM-based response generation.
- **Timestamp-Based Navigation:** Identifies relevant tutorial videos and timestamps.
- **Local LLM Integration:** Uses Ollama to run language models locally.
- **Context-Aware Responses:** Generates answers based on retrieved course material.
- **Course-Specific Assistance:** Designed to answer questions related to the available educational content.

- ## 📸 Project Screenshots

### 🤖 AI-Powered Question Answering

The RAG-based assistant answers student questions by retrieving
relevant lecture content and identifying the corresponding
video titles and timestamps.

![RAG Assistant Output](rag-output.png)

### ⚙️ Embedding Generation Process

Lecture transcripts are converted into vector embeddings
using Ollama and BGE-M3 for semantic retrieval.

![Embedding Generation](embedding-process.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| OpenAI Whisper | Audio transcription and translation |
| Ollama | Local model execution |
| Llama 3.2 | AI response generation |
| BGE-M3 / Nomic Embed Text | Text embedding models |
| Scikit-learn | Cosine similarity calculation |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Joblib | Embedding storage |
| FFmpeg | Video-to-audio conversion |
| JSON | Transcription and metadata storage |

## 🏗️ System Architecture

The application follows a Retrieval-Augmented Generation pipeline.

### Phase 1: Data Processing

Video Lectures  
↓  
Audio Extraction using FFmpeg  
↓  
Speech Transcription using Whisper  
↓  
Text Segmentation with Timestamps  
↓  
Embedding Generation using Ollama  
↓  
Embedding Storage using Joblib  

### Phase 2: Question Answering

User Question  
↓  
Query Embedding Generation  
↓  
Cosine Similarity Search  
↓  
Top 5 Relevant Video Chunks  
↓  
Context Construction  
↓  
Llama 3.2 Response Generation  
↓  
Answer with Relevant Videos and Timestamps  

## 📂 Project Structure

```text
AI-Course-Assistant-RAG/
│
├── create_chunks.py
├── process_video.py
├── read_chunks.py
├── process_incoming.py
├── embeddings.joblib
├── README.md
│
├── videos/
│   └── Lecture videos
│
├── audios/
│   └── Extracted audio files
│
└── jsons/
    └── Transcribed lecture chunks
```

The `videos`, `audios`, and `jsons` directories are used by the processing pipeline and may need to be created locally.

## ⚙️ How It Works

### Step 1: Video Processing

The system extracts audio from educational videos using FFmpeg.

**File:** `process_video.py`

### Step 2: Speech Transcription

Whisper processes the audio files and converts spoken content into text.

The transcription is divided into segments containing:

- Video number
- Video title
- Start timestamp
- End timestamp
- Transcribed text

**File:** `create_chunks.py`

### Step 3: Embedding Generation

Each text segment is converted into a numerical vector representation using an embedding model hosted through Ollama.

The generated embeddings and their metadata are stored in a Joblib file.

**File:** `read_chunks.py`

### Step 4: Semantic Search

When a student asks a question:

1. The question is converted into an embedding.
2. Cosine similarity is calculated against stored embeddings.
3. The five most relevant video segments are retrieved.
4. Retrieved segments are supplied as context to the LLM.

### Step 5: Response Generation

Llama 3.2 processes the retrieved information and generates a response that helps students identify relevant course videos and timestamps.

**File:** `process_incoming.py`

## 💻 Installation

### Prerequisites

- Python 3
- Ollama
- FFmpeg
- Required Python libraries

### Install Python Dependencies

```bash
pip install openai-whisper pandas numpy scikit-learn joblib requests
```

### Install Ollama Models

```bash
ollama pull llama3.2
ollama pull bge-m3
ollama pull nomic-embed-text
```

**Note:** The current scripts use different embedding models. Before running the complete pipeline, configure the same embedding model in both `read_chunks.py` and `process_incoming.py`, then regenerate the embeddings.

### Run the Application

Ensure Ollama is running locally.

Process videos:

```bash
python process_video.py
```

Generate transcription chunks:

```bash
python create_chunks.py
```

Generate embeddings:

```bash
python read_chunks.py
```

Start the question-answering interface:

```bash
python process_incoming.py
```

The application runs through a command-line interface.

## 💡 Example Use Case

**User Question:**

"Which video explains JavaScript functions?"

**Expected Response:**

The assistant identifies relevant lecture segments and provides information about the videos and timestamps where JavaScript functions are discussed.

The exact answer depends on the available course content.

## 🎯 Applications

- AI-powered educational assistants
- Video lecture search systems
- Online learning platforms
- Course content navigation
- Intelligent knowledge retrieval
- Educational question-answering systems

## 🔮 Future Enhancements

- Develop a Streamlit or React-based user interface.
- Integrate a vector database such as FAISS or ChromaDB.
- Add clickable video timestamp links.
- Support multiple educational courses.
- Implement conversational memory.
- Add source references and relevance scores.
- Improve retrieval accuracy.

## 👨‍💻 Project Contributions

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG)
- Natural Language Processing
- Speech-to-Text Processing
- Vector Embeddings
- Semantic Similarity Search
- Local Large Language Model Integration
- AI-Based Educational Applications

## 📄 License

Add a license if you intend to make the project available for reuse.
