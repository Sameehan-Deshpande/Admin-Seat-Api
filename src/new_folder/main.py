from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles  import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from new_folder.routers import events,tickethandlers,auth

app=FastAPI(title="admin-api", version="1.0.0")

app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_credentials=True,allow_methods=["*"], allow_headers=["*"],)

app.include_router(events.router)
app.include_router(auth.router)
app.include_router(tickethandlers.router)

STATIC_DIR = Path(__file__).resolve().parent / "static"
if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def serve_index():
    index_file = STATIC_DIR / "index.html"
    if index_file.exists():
        return FileResponse(index_file)
    return {"status": "admin api running"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
