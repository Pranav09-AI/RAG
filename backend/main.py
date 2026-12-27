from fastapi import FastAPI,UploadFile, HTTPException
from pathlib import Path
app = FastAPI()

@app.get("/")
def health():
    return {
        "Status": "Working good"
    }
upload_dir = Path("uploads")
upload_dir.mkdir(parents=True, exist_ok=True)
MAX_FILE_SIZE = 20 *1024 * 1024

@app.post("/upload")
async def upload_file(file: UploadFile):
    if file.size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code= 400,
            detail="Max file size 20mb"
        )
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code= 415,
            detail= "Only pdf supported."
        )
    save_path = upload_dir/ file.filename

    contents = await file.read()

    save_path.write_bytes(contents)

    return{
        "filename": file.filename,
        "content_type": file.content_type
    }
