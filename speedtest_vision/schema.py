from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel


class OCRResult(BaseModel):
    download: float | None
    upload: float | None
    ping: float | None


parser = JsonOutputParser(pydantic_object=OCRResult)
