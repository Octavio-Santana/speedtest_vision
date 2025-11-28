import base64
from io import BytesIO


def convert_to_base64(pil_image):
    """
    Convert PIL images to Base64 encoded strings

    :param pil_image: PIL image
    :return: Re-sized Base64 string
    """
    # garante que está em RGB (remove canal alpha/transparência)
    if pil_image.mode == 'RGBA':
        pil_image = pil_image.convert('RGB')

    buffered = BytesIO()
    pil_image.save(buffered, format='JPEG')
    img_str = base64.b64encode(buffered.getvalue()).decode('utf-8')
    return img_str
