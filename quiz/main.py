from fastapi import FastAPI

app = FastAPI()

saying = [
    "Today is the tomorrow you hoped for yesterday.",
    "No pain, No gain.",
    "Stay hungry, stay foolish.",
    "When life gives you lemons, make lemonade.",
    "Dream big, work hard.",
    "Love yourself first.",
    "Never stop learning.",
    "Simple is the Best.",
    "If you can't fly then run, if you can't run then walk, if you can't walk then crawl, but whatever you do you have to keep moving forward.",
    "If you're going through hell, keep going."
    ]

@app.get("/saying/")
def saying(idx: int):
    return{
        "saying": saying[idx]
    }