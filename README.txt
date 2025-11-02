Emotion Companion — Smart Mood Tracker
====================================================
PROJECT TITLE: Emotion Companion – Smart Mood Tracker
AUTHOR: Xiaoyan Cao
UNIT: COMP9001

🔹 OVERVIEW
Emotion Companion is a Python-based mood tracking assistant.
It lets users record daily emotions, visualize emotional trends, and (optionally) receive AI-generated self-care suggestions via OpenAI.
The program demonstrates file I/O, basic ML/LLM integration (optional), data visualization, and modular design.

🔹 FEATURES

Daily mood entry and short note logging

Persistent storage using JSON (file I/O)

Visualization of emotional trends using matplotlib (PNG output)

Optional AI suggestions via OpenAI API (lazy import, exception-safe)

Simple predictive component estimating next-day sentiment trend

Modular architecture: analyzer, mood, ai_suggestor, predictor, viz, storage_manager

🔹 FILE STRUCTURE

FINALPRO/
│
├── main.py               # CLI entry point
├── ai_suggestor.py       # Optional AI suggestions (OpenAI integration)
├── analyzer.py           # Mood aggregation & ASCII report generator
├── predictor.py          # Basic trend predictor (least-squares)
├── viz.py                # Visualization / PNG report generator
├── mood.py               # MoodEntry class / model
├── storage_manager.py    # File I/O for moods.json
├── utils.py              # Helper utilities and constants
│
├── data/
│   └── moods.json        # Saved mood entries (created automatically)
│
├── tests/                # Unit tests
├── README.txt            # This file
└── requirements.txt      # Dependency list


🔹 HOW TO RUN

1️⃣ Ensure Python 3.9+ is installed.

2️⃣ (Recommended) Create and activate a virtual environment:

python3 -m venv .venv
source .venv/bin/activate


3️⃣ Install dependencies:

pip install -r requirements.txt


4️⃣ Run the application:

python main.py


🔹 OPTIONAL: LLM / OpenAI Integration

To enable LLM-driven suggestions, set two environment variables:

export LLM_PROVIDER=openai
export OPENAI_API_KEY="your_api_key_here"


The code falls back to a local heuristic if LLM_PROVIDER is not set.

🔹 OPTIONAL DEPENDENCIES

Both matplotlib and openai are optional modules.
You can install all recommended dependencies at once:

pip install -r requirements.txt


Or install only what you need:

pip install matplotlib   # for visualization
pip install openai       # for AI suggestions


🔹 DATA DIRECTORY

Ensure the data directory exists before running (it will be created automatically if missing):

mkdir -p data


All mood logs are stored as JSON under data/moods.json.

🔹 RUN TESTS

To execute basic unit tests (if available):

pytest tests


This validates key functions such as file I/O, predictor logic, and emotion aggregation.

🔹 PLATFORM NOTE

Visualization uses macOS’s open command to display generated PNG reports automatically.
On Linux or Windows, the file will be saved under reports/;
open it manually or modify the subprocess call accordingly.

🔹 EXAMPLE USAGE

Welcome to Emotion Companion!
Menu (CLI):

[1] Log new mood  
[2] View mood history  
[3] Generate visualization  
[4] Get AI suggestion (if configured)  
[5] Exit


Example flow:

User chooses [1], inputs emotion “grateful” and a short note.

System saves the entry to data/moods.json.

Later, user selects [3] to generate a PNG trend report for the past week.

🔹 ADVANCED PYTHON CONCEPTS USED

File I/O – Reading and writing structured JSON data

Exception Handling – Robust handling for file and API operations

OOP & Modular Design – MoodEntry class and decoupled architecture

External Libraries – matplotlib (visuals), openai (optional)

Data Structures – Lists and dictionaries for entries and analysis

Optional API Layer – Lazy import + environment-based configuration

🔹 KNOWN LIMITATIONS

OpenAI suggestions require a valid API key and may incur external calls.

Visualization relies on platform-specific open command (tested on macOS).

Predictor uses a simple least-squares regression for demonstration, not full-scale ML forecasting.

🔹 AUTHOR NOTE

Created for COMP9001 Final Project (Semester 2, 2025).

In today’s fast-paced world of study, work, and social life, we often become so occupied with achieving and connecting that we forget to pause and truly feel.
Emotion Companion was created as a small but meaningful tool to record those feelings — a simple way to check in with yourself, reflect on your mood, and, if desired, let AI offer gentle insights or suggestions.
Mental health is deeply connected to physical health, and this project is a reminder that balance and awareness are as important as productivity.
I hope everyone who uses this program can find moments of calm and emotional balance amidst their busy days. 💙


====================================================