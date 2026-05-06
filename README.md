# Primitive Translate System

A simple word translation system based on custom feature embeddings and cosine similarity.

## Structure

- `en.txt`: English word embeddings (3000 words).
- `es.txt`: Spanish word embeddings (3000 words).
- `generate_data.py`: Script to generate the embedding files with sample data and filler.
- `translate.py`: The main translation system.
- `requirements.txt`: Python dependencies.

## Setup

1. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Generate data:
   ```bash
   python3 generate_data.py
   ```

## Usage

Run the translation script:
```bash
python3 translate.py
```

Enter an English word (e.g., `dog`, `cat`, `red`, `whale`) and the system will find the most semantically similar Spanish word based on the loaded vectors.
