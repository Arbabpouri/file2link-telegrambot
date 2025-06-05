from fastapi import FastAPI



app = FastAPI()


@app.get('/download/{file_id}')
async def download_file(file_id: str):
    
    pass
