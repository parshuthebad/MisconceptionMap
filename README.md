# MisconceptionMap

**Find where a student's reasoning breaks — and help them understand why.**

MisconceptionMap is an educational web app for reviewing handwritten maths, physics, and chemistry work. A student uploads a photo and can add a written or spoken explanation. The app returns a step-by-step transcription, the first incorrect step, a misconception label, a learning hint, a practice question, and short feedback in a supported language.

> **Important:** AI-generated feedback is an educational aid, not a verified grade or a substitute for a teacher. Review ambiguous handwriting and model output.

## Features

- Upload a JPEG, PNG, or WebP photo (maximum 8 MB).
- Optional explanation transcript and browser speech recognition.
- English, Hindi, Telugu, Tamil, Bengali, and Marathi feedback.
- First-error-step analysis and targeted hints.
- Browser text-to-speech for feedback.
- Teacher dashboard with aggregate misconception counts.
- SQLite logging.
- Demo mode when no Anthropic key is configured.

## Architecture

```text
Browser (index.html)
  | multipart image + language + transcript
  v
FastAPI (app.py)
  |-- Demo response when ANTHROPIC_API_KEY is empty
  |-- Anthropic vision model when a key is configured
  v
Structured feedback JSON --> Browser
  |
  +--> SQLite misconception log --> /api/dashboard
```

## Requirements

- Python 3.10 or newer
- A modern browser
- Optional: Anthropic API key for live image analysis

## Run locally

### Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app:app --reload
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app:app --reload
```

Open **http://127.0.0.1:8000**. The app uses a canned demonstration response when no API key is configured, so the UI can be explored without paid API access.

## Enable live AI analysis

Set your own key in the environment before starting the server. Do not commit keys to Git.

PowerShell:
```powershell
$env:ANTHROPIC_API_KEY = "your-key"
$env:MODEL = "claude-3-5-sonnet-latest"
uvicorn app:app --reload
```

macOS / Linux:
```bash
export ANTHROPIC_API_KEY="your-key"
export MODEL="claude-3-5-sonnet-latest"
uvicorn app:app --reload
```

The model name must be enabled for your Anthropic account. You are responsible for API usage and charges.

## API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serves the web application |
| POST | `/api/analyze` | Accepts multipart fields `image` (required), `language`, and `transcript` |
| GET | `/api/dashboard` | Returns total logged analyses and the eight most common tags |
| POST | `/api/demo-seed` | Adds sample dashboard entries |

Example request:
```bash
curl -X POST http://127.0.0.1:8000/api/analyze \
  -F "image=@solution.jpg" \
  -F "language=te" \
  -F "transcript=I moved the number to the other side"
``

Interactive API documentation is available at **http://127.0.0.1:8000/docs**.

## Data and privacy

- Uploaded images are processed for the request and are not intentionally saved by this application.
- Aggregate misconception tags and subject names are stored in the local SQLite database.
- If live AI is enabled, the image and prompt are sent to the configured Anthropic API. Check the provider's current data terms before using real student work.
- Use consented, non-sensitive sample work during development. Do not upload identifiable student information unnecessarily.
- The SQLite database is local by default; configure `DB_PATH` for a different location.

## Evaluation

The repository includes an evaluation script at `run_eval.py`. The expected CSV and image directories are `eval/labels.csv` and `eval/samples/`. Install the optional `requests` package, start the server with a real model key, then run:

```bash
pip install requests
python run_eval.py
``

Each CSV row must contain `filename,first_error_step`; use `0` when the expected result is that no step is incorrect. The reported accuracy is only meaningful for a representative, correctly labelled evaluation set.

## Troubleshooting

- **Module not found:** activate the virtual environment and run `pip install -r requirements.txt`.
- **Upload rejected:** use JPEG, PNG, or WebP and keep the file below 8 MB.
- **AI request fails:** verify `ANTHROPIC_API_KEY`, model availability, network access, and account billing.
- **Port already in use:** run `uvicorn app:app --reload --port 8001` and open port 8001.
- **Teacher chart is empty:** submit a demo analysis or use the sample-data button.

## Project structure

```text
.
├── app.py
├── index.html
├── requirements.txt
├── run_eval.py
└── README.md
```

## License

See the repository's license file, if present.
