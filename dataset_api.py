from fastapi import FastAPI
from fastapi.responses import FileResponse
import gdown
import os

app = FastAPI()

FILE_ID = "1W0uTageUMYak4zEHIlsb5p3pTujKmQqv"
OUT_FILE = "finops.csv"

@app.on_event("startup")
def download():
    if not os.path.exists(OUT_FILE):
        gdown.download(
            f"https://drive.google.com/uc?id={FILE_ID}",
            OUT_FILE,
            quiet=False
        )

@app.get("/dataset")
def get_dataset():
    return FileResponse(OUT_FILE, media_type="text/csv")
