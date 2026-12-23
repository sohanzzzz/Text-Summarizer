from fastapi import FastAPI,Request
from pydantic import BaseModel
from transformers import T5ForConditionalGeneration,T5Tokenizer
import torch
import re
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI, Request, UploadFile,File, HTTPException
from pathlib import Path
import tempfile
import os
from document_processor import extract_text
from dotenv import load_dotenv
load_dotenv()
app=FastAPI(title="Text Summarizer",description="Text Summarizer using T5", version="1.0")

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

import os

HF_REPO_ID = "Sohanz/t5-text-summarizer"
HF_TOKEN = os.getenv("HF_TOKEN")

tokenizer = T5Tokenizer.from_pretrained(
    HF_REPO_ID,
    token=HF_TOKEN
)

model = T5ForConditionalGeneration.from_pretrained(
    HF_REPO_ID,
    token=HF_TOKEN
)
#device selection 
import torch
if torch.backends.mps.is_available():
    device=torch.device("mps")
elif torch.cuda.is_available():
    device=torch.device("cuda")
else:
    device=torch.device("cpu")
model.to(device)

#templating
templates=Jinja2Templates(directory="templates")

#input Schema
class DialogueInput(BaseModel):
    dialogue: str


def clean_data(text):
    text=re.sub(r"\r\n"," ",text)
    text=re.sub(r"\s+"," ",text)
    text=re.sub(r"\<.*?>"," ",text)
    text = text.strip().lower()
    return text

def summarize_dialogue(dialogue):
    dialogue = clean_data(dialogue) # clean

    # tokenize
    inputs = tokenizer(
        dialogue,
        padding="max_length",
        max_length=512,
        truncation=True,
        return_tensors="pt"
    ).to(device)

    # generate the summary => token ids
    model.to(device)
    targets = model.generate(
        input_ids=inputs["input_ids"],
        attention_mask=inputs["attention_mask"],
        max_length=150,
        num_beams=4,
        early_stopping=True
    )
    
    # decoded our output
    summary = tokenizer.decode(targets[0], skip_special_tokens=True) # EOS, SEP
    return summary

#api endpoints
@app.post("/summarize/")
async def Summarize(dialogue_input: DialogueInput):
    summary=summarize_dialogue(dialogue_input.dialogue)
    return summary

@app.post("/summarize-file/")
async def summarize_file(file: UploadFile = File(...)):

    # Check file extension
    extension = Path(file.filename or "").suffix.lower()

    allowed_extensions = {".pdf", ".doc", ".docx", ".ppt", ".pptx"}

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file format."
        )

    # Read uploaded file
    contents = await file.read()

    if not contents:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    temp_path = None

    try:
        # Temporarily save uploaded file
        with tempfile.NamedTemporaryFile(
            suffix=extension,
            delete=False
        ) as temp:

            temp.write(contents)
            temp_path = temp.name

        # Extract text
        extracted_text = extract_text(temp_path)

        # Generate summary using your existing T5 function
        summary = summarize_dialogue(extracted_text)

        return {
            "filename": file.filename,
            "summary": summary
        }

    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )
