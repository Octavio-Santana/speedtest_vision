import io
from http import HTTPStatus

from fastapi import APIRouter, File, HTTPException, UploadFile
from langchain_ollama import ChatOllama
from PIL import Image

from speedtest_vision.image_utils import convert_to_base64
from speedtest_vision.prompt_builder import build_prompt
from speedtest_vision.schema import OCRResult, parser

router = APIRouter(prefix='/vision', tags=['vision'])

llm = ChatOllama(model='llama3.2-vision:11b', temperature=0.0)


@router.post(
    '/ocr-speedtest', status_code=HTTPStatus.OK, response_model=OCRResult
)
async def analyse_image(file: UploadFile = File(...)):
    try:
        contents = await file.read()

        pil_image = Image.open(io.BytesIO(contents))

        image_b64 = convert_to_base64(pil_image)

        prompt = build_prompt(image_b64)

        response = llm.invoke([prompt])

        result = parser.parse(response.content)

        return result

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
