from fastapi import FastAPI

app = FastAPI(title="Gluten-free Europe")

@app.get('/health')
def health():
    return {'status':'ok'}
