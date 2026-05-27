from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI
from fastapi.responses import StreamingResponse, JSONResponse
from src.detector import generate_frames, get_last_event
from src.parking_logic import get_dashboard_stats
from src.detector import set_mode



app = FastAPI(title="Smart Parking System API")

@app.get("/")
def root():
    return {"status": "FastAPI backend running"}

# 🎥 Live camera feed
@app.get("/video_feed")
def video_feed():
    return StreamingResponse(
        generate_frames(),
        media_type="multipart/x-mixed-replace; boundary=frame"
    )

# 📊 Dashboard data
@app.get("/stats")
def stats():
    return JSONResponse(get_dashboard_stats())

# ✅ Last detected event (for green popup)
@app.get("/last_event")
def last_event():
    return JSONResponse(get_last_event())

@app.post("/set_mode/{mode}")
def update_mode(mode: str):
    set_mode(mode.upper())
    return {"mode": mode.upper()}
