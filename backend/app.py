from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title='KrasCTF Platform')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
)

@app.get('/')
async def root():
    return {'message': 'KrasCTF Platform API'}

@app.get('/api/status')
async def status():
    return {'status': 'running', 'version': '1.0.0'}

@app.get('/api/labs')
async def labs():
    return [{'name': 'Caesar Cipher', 'category': 'cryptography'}]
