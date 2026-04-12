from pathlib import Path

from fastapi import FastAPI, Form, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import store

TEMPLATE_DIR = Path(__file__).resolve().parent / "templates"
templates = Jinja2Templates(directory=str(TEMPLATE_DIR))

app = FastAPI(
    title="Cooldown List",
    description=(
        "A simple patience game: list a want, wait it out, then decide calmly."
    ),
    version="0.1.0",
)


@app.get("/health")
def health():
    return {"status": "ok", "service": "cooldown-list"}


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    items = store.list_items_newest_first()
    return templates.TemplateResponse(
        request,
        "index.html",
        {"items": items},
    )


@app.post("/items", status_code=status.HTTP_303_SEE_OTHER)
def create_item(
    title: str = Form(...),
    note: str = Form(""),
    cooldown_days: int = Form(7),
):
    title = title.strip()
    if not title:
        return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)
    days = max(1, min(cooldown_days, 365))
    store.add_item(title=title, note=note.strip(), cooldown_days=days)
    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)


@app.post("/items/{item_id}/delete", status_code=status.HTTP_303_SEE_OTHER)
def delete_item(item_id: int):
    store.delete_item(item_id)
    return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)
