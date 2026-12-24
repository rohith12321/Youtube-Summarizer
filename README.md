# YouTube Video Summarizer

A Gradio-based web application that generates summaries of YouTube videos using their transcripts and a pretrained DistilBART model. The model runs locally without requiring an external LLM API.

## Features

- Extracts transcripts from YouTube video URLs.
- Supports standard YouTube links, Shorts and shortened URLs.
- Uses token-based chunking to handle long transcripts.
- Attempts to preserve sentence boundaries while splitting text.
- Supports concise and detailed summaries.
- Runs locally on CPU.

## Tech Stack

- Python
- PyTorch
- Hugging Face Transformers
- YouTube Transcript API
- Gradio

## How It Works

1. Extracts the video ID from the provided YouTube URL.
2. Retrieves and combines the available English captions.
3. Tokenizes the transcript using the DistilBART tokenizer.
4. Divides the transcript into balanced chunks of up to 900 tokens, accounting for sentence boundaries where possible.
5. Summarizes each chunk independently.
6. Combines the intermediate summaries based on the selected mode.

### Summarization Modes

| Mode | Description |
|------|-------------|
| Concise | Recursively summarizes the combined intermediate summaries to produce a shorter final summary. |
| Detailed | Concatenates individual chunk summaries to retain more information. |

## Model

[sshleifer/distilbart-cnn-12-6](https://huggingface.co/sshleifer/distilbart-cnn-12-6)

The application uses the SafeTensors version of DistilBART, a distilled BART model fine-tuned for abstractive text summarization.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/rohith12321/YouTube-Summarizer.git
cd YouTube-Summarizer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the model

```bash
python download_script.py
```

This downloads approximately 1.22 GB of model weights and associated files. This step is required only once.

### 5. Launch the application

```bash
python app.py
```

Open the local URL displayed in the terminal.

## Usage

1. Paste a YouTube video URL into the input field.
2. Enable or disable the Detailed Summary checkbox.
3. Click Submit.
4. Wait for the generated summary to appear.

## Project Structure

```text
YouTube-Summarizer/
├── app.py                 # Gradio interface
├── transcript.py          # URL parsing and transcript extraction
├── text_summarizer.py     # Tokenization, chunking and summarization
├── download_script.py     # Model download
├── requirements.txt       # Python dependencies
├── .gitignore
└── README.md
```

## Limitations

- Videos must have accessible English captions.
- Automatically generated captions may contain transcription errors.
- Recursive summarization can result in information loss.
- Generated summaries may contain factual inaccuracies.
- Processing time increases with transcript length.
- An internet connection is required to retrieve YouTube transcripts.