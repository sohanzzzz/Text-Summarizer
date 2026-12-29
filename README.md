# T5 Text Summarizer

An end-to-end text summarization application powered by a fine-tuned
**T5 (Text-to-Text Transfer Transformer)** model. The application
provides a web interface for summarizing pasted text and supported
document files.

## Features

-   **Text summarization:** Enter text directly and generate a concise
    summary.
-   **Document summarization:** Upload supported documents and summarize
    their extracted text.
-   **Fine-tuned T5 model:** Loads the trained model and tokenizer from
    the local `saved_summary_model/` directory.
-   **Web interface:** Simple browser-based interface served by FastAPI.
-   **Document text extraction:** Supports PDF, DOC, DOCX, PPT, and PPTX
    files through the document-processing module.
-   **Docker support:** Run the application in a container with its
    model and application files packaged together.

## Tech stack

-   Python
-   FastAPI
-   Uvicorn
-   Hugging Face Transformers
-   PyTorch
-   SentencePiece
-   HTML, CSS and JavaScript
-   Docker
-   PyMuPDF
-   python-docx
-   python-pptx

## Project structure

``` text
Text-Summarizer/
├── app.py
├── document_processor.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── README.md
├── saved_summary_model/
│   ├── config.json
│   ├── tokenizer files
│   └── model weights
├── templates/
│   └── index.html
└── static/
    ├── script.js
    ├── style.css
    └── briefly_favicon.png
```

The exact contents of `saved_summary_model/` depend on the files saved
during model training. The training notebook and dataset files may also
be kept in the repository if you want to document or reproduce the
training process.

## Getting started

### Prerequisites

For local execution, install:

-   Python 3.11 (recommended for the current project environment)
-   pip

For Docker execution, install Docker Desktop or Docker Engine.

### 1. Clone the repository

``` bash
git clone https://github.com/<your-username>/<your-repository>.git
cd <your-repository>
```

Replace the repository URL with your actual GitHub repository URL.

### 2. Create and activate a virtual environment

**Windows PowerShell:**

``` powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

``` bash
pip install -r requirements.txt
```

### 4. Run the application

``` bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

Open the following address in your browser:

``` text
http://localhost:8000
```

The application loads the tokenizer and fine-tuned model from
`saved_summary_model/`. Make sure this directory is present in the
project root before starting the application.

## Run with Docker

The project includes a Dockerfile that packages the FastAPI application,
frontend assets, dependencies, and saved model.

### 1. Build the Docker image

Run this command from the project root:

``` bash
docker build -t t5-text-summarizer .
```

### 2. Start a container

``` bash
docker run -d --name t5-summarizer -p 8000:8000 t5-text-summarizer
```

### 3. Open the application

Visit:

``` text
http://localhost:8000
```

### Useful Docker commands

View application logs:

``` bash
docker logs -f t5-summarizer
```

Stop the container:

``` bash
docker stop t5-summarizer
```

Start it again:

``` bash
docker start t5-summarizer
```

Remove the container:

``` bash
docker rm -f t5-summarizer
```

If you change application code or frontend files after building the
image, rebuild the image and recreate the container for those changes to
appear inside Docker.

## How it works

1.  The user enters text or uploads a supported document through the web
    interface.
2.  For uploaded documents, the document-processing module extracts the
    text.
3.  The frontend sends the text to the corresponding FastAPI endpoint.
4.  FastAPI passes the input to the locally saved fine-tuned T5 model
    and tokenizer.
5.  The model generates a summary.
6.  The API returns the generated summary to the frontend for display.

## API endpoints

  -----------------------------------------------------------------------
  Method                  Endpoint                Purpose
  ----------------------- ----------------------- -----------------------
  `GET`                   `/`                     Serves the web
                                                  interface

  `POST`                  `/summarize/`           Generates a summary
                                                  from submitted text

  `POST`                  `/summarize-file/`      Extracts text from an
                                                  uploaded supported
                                                  document and summarizes
                                                  it
  -----------------------------------------------------------------------

Interactive API documentation is available at:

``` text
http://localhost:8000/docs
```

## Model

This application uses a fine-tuned T5 model. T5 treats many NLP tasks as
text-to-text problems: it receives input text and generates output text.

The trained model and tokenizer are loaded from the local
`saved_summary_model/` directory at application startup. This avoids
downloading the base model on every run, provided the saved model
directory is included.

For reproducibility, add details here about your training dataset, base
checkpoint, training configuration, evaluation results, and any
preprocessing or generation settings used. Only report metrics that you
have actually measured.

## Supported document formats

The document-processing module is intended to extract text from:

-   PDF
-   DOC
-   DOCX
-   PPT
-   PPTX

Extraction quality depends on the document. Image-only or scanned PDFs
may require OCR, which is not included unless separately implemented.

## Limitations

-   The model can produce inaccurate, incomplete, or overly compressed
    summaries.
-   Very large documents may exceed the model's input limits or
    available memory.
-   Scanned documents may not yield usable text without OCR.
-   Model inference speed depends on available CPU/GPU resources.
-   The model is loaded into memory when the application starts, so
    startup time and memory usage depend on the model and environment.

## Future improvements

-   Add automated tests for API endpoints and document extraction.
-   Add input validation and clearer handling of unsupported or empty
    files.
-   Evaluate summary quality on a held-out dataset and document the
    results.
-   Add configurable summary length and generation parameters.
-   Add OCR support for scanned documents.
-   Improve logging and monitoring.

## License

Add a license before distributing or reusing this project publicly. If
no license is provided, the repository's contents are not automatically
licensed for reuse.

------------------------------------------------------------------------

**Note:** This README describes the application and the local/Docker run
procedures. It does not imply that the application is currently deployed
publicly.
