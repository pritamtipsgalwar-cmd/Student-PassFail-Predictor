from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from model import predict

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/predict", response_class=HTMLResponse)
def get_prediction(request: Request, hours: float = Form(...), attendance: float = Form(...)):
    result = predict(hours, attendance)
    return templates.TemplateResponse("index.html", {
        "request": request,
        "result": result
    })git status