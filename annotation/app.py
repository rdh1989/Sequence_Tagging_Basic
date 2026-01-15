from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import re, json

app = FastAPI()

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "annotations"
DATA_DIR.mkdir(exist_ok=True)

templates = Jinja2Templates(directory="./annotation/templates")
app.mount("/static", StaticFiles(directory="./annotation/static"), name="static")

TAGS = ["O", "B-SOFTWARE", "B-VERSION", "B-SERVER", "B-STEP"]

SOFTWARES = {"oracle", "mysql"}
STEP_PATTERN = r"\d+\."
VERSION_PATTERN = r"\d+(\.\d+)*[a-z]?"
SERVER_PATTERN = r"(prod|test|qa|stage)-[a-z]+-\d+"

def tokenize(text):
    text = text.lower().strip()
    return re.findall(r"\b\w+[\w.-]*|\d+\.", text)

def auto_tag(tok):
    if re.fullmatch(STEP_PATTERN, tok):
        return "B-STEP"
    if tok in SOFTWARES:
        return "B-SOFTWARE"
    if re.fullmatch(VERSION_PATTERN, tok):
        return "B-VERSION"
    if re.fullmatch(SERVER_PATTERN, tok):
        return "B-SERVER"
    return "O"

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/tokenize")
async def tokenize_text(payload: dict):
    tokens = tokenize(payload["text"])
    tags = [auto_tag(t) for t in tokens]
    return {"tokens": tokens, "tags": tags}

@app.post("/save")
async def save(payload: dict):
    out = DATA_DIR / f"{payload['cr_id']}.json"
    with open(out, "w") as f:
        json.dump(payload, f, indent=2)
    return {"status": "saved"}

@app.get("/export")
def export_all():
    dataset = []
    for f in DATA_DIR.glob("*.json"):
        with open(f) as jf:
            dataset.append(json.load(jf))
    out = BASE_DIR / "./data/train_v1.json"
    with open(out, "w") as f:
        json.dump(dataset, f, indent=2)
    return {"status": "exported", "file": "train_v1.json"}
