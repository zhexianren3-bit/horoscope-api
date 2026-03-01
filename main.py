from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"msg": "星座运势API"}
@app.get("/today")
def today( zodiac: str = "白羊座"):
    return {"success": True, "zodiac": zodiac, "luck": "85", "money": "90"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
