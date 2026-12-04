# KZ AI Lite

A lightweight, locally running AI assistant powered by Qwen 2.5 3B and Ollama.

## Features
- Lightweight AI model
- Local AI processing
- Turkish language support
- Simple Tkinter interface
- No API key required

## Requirements
- Python 3
- Ollama
- Qwen 2.5 3B

## Installation

1. Install Python.
2. Install Ollama.
3. Download the model:

```bash
ollama pull qwen2.5:3b
```

4. Install dependencies:

```bash
pip install requests pypdf
```

5. Run the application:

```bash
python kz_ai_lite.py
```

## Privacy

KZ AI Lite sends prompts to your locally running Ollama service. No cloud AI API is required.

## License

See the repository license for usage terms.
