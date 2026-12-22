
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="GODFORGE AI ULTIMATE",
    description="Ultimate AI Creation Platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def home():
    return {
        "name": "GODFORGE AI ULTIMATE",
        "status": "online",
        "message": "Welcome to the ultimate AI creation platform"
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.get("/engines")
async def engines():
    return {
        "creative_engines": [
            "IMAGE", "VIDEO", "ANIME", "MANGA", "AUDIO"
        ],
        "game_engines": [
            "UNREAL", "UNITY", "GODOT", "COCOS", "DEFOLD"
        ]
    }
