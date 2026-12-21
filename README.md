# AI Mock Interviewer — Real-Time Multimodal Interview Platform

A **privacy-first, 100% local AI Mock Interviewer** for Windows that conducts realistic, two-way technical interviews using live camera telemetry, microphone input, local speech recognition, offline text-to-speech, and a locally hosted LLM (Ollama).

> **No cloud APIs. No video recording. All audio, video, and interview data stay strictly on your machine.**

---

## ✨ Key Features

- **Configurable Technical Interviews**
  - Roles: Backend Developer, Frontend Developer, Python Developer, AI/ML Engineer, and Data Scientist.
  - Dynamic niche/topic focus, difficulty levels (Beginner, Intermediate, Advanced), and custom durations.
- **Real-Time Conversational Voice Engine (`voice_engine.py`)**
  - Continuous microphone capture via `sounddevice`.
  - Voice activity & silence detection via **Silero VAD** (with RMS energy fallback).
  - Local speech-to-text powered by **`faster-whisper`**.
  - Context-aware follow-up questions via **Ollama** (`llama3`, `qwen2.5:7b`, etc.) with anti-repetition memory.
  - Offline speech synthesis via **Piper TTS** (or `pyttsx3`) with **full-duplex barge-in interruption**.
  - Supports **English, Hindi, and Hinglish** conversational modes.
- **Real-Time Computer Vision (Privacy-Focused)**
  - OpenCV + MediaPipe landmark tracking for face visibility, approximate gaze direction, head pose, and shoulder posture alignment.
  - Frames are processed in RAM and immediately discarded—no emotion or personality inference.
- **Analytics & Local Storage**
  - Objective speech metrics (WPM, filler words, answer duration, relevance, rubric scores) clearly separated from approximate CV estimates.
  - Local **SQLite** database with one-click session history deletion.

---

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Desktop UI** | PyQt6 (plus standalone HTML/JS live preview) |
| **Computer Vision** | OpenCV, MediaPipe, NumPy |
| **Audio & Speech** | `sounddevice`, Silero VAD, `faster-whisper`, Piper TTS / `pyttsx3` |
| **Local LLM** | Ollama (`localhost:11434`) |
| **Database** | SQLite |

---

## 🚀 Quick Start (Windows)

powershell
# 1. Clone the repository
git clone [https://github.com/idealhacker-byte/ai-mock-interviewer.git](https://github.com/idealhacker-byte/ai-mock-interviewer.git)
cd ai-mock-interviewer

# 2. (Optional) Create & activate virtual environment
python -m venv venv
.\venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Pull & start local LLM (Ollama)
ollama pull qwen2.5:7b
ollama serve

# 5. Run the standalone Voice Engine
python voice_engine.py

# 6. Run the full desktop application
python main.py
   

