from fastapi import FastAPI

from speedtest_vision.routers import vision

app = FastAPI(
    title='Speed Test Vision API',
    version='1.0.0',
    description="""
    API para análise de imagens usando modelo de visão multimodal
    """,
)

app.include_router(vision.router)
