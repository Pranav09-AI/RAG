from fastapi import FastAPI,UploadFile, HTTPException

app = FastAPI()

@app.get("/")
def health():
    return {
        "Status": "Working good"
    }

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
    return{
        "filename": file.filename,
        "content_type": file.content_type
    }
