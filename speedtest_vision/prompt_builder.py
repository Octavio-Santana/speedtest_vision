def build_prompt(image_b64):

    prompt = """
    Você é um modelo de OCR especializado em imagens de testes de velocidade de internet.
    Sua tarefa é:

    1. Ler os valores exibidos na imagem de teste de velocidade.
    2. Extraia SOMENTE as métricas:
    - Download (em Mbps)
    - Upload (em Mbps)
    - Ping (em ms)
    3. Ignore outras informações como jitter, anúncios, links ou datas.
    4. Retorne sempre em formato JSON:

    {
    "download": <número ou null>,
    "upload": <número ou null>,
    "ping": <número ou null>
    }

    5. Use números decimais com ponto. Se não encontrar o valor, use null.
    6. Não explique nada além do JSON.
    """

    # From base64 data
    message = {
        "role": "user",
        "content": [
            {"type": "text", "text": f"{prompt}"},
            {
                "type": "image",
                "base64": f"{image_b64}",
                "mime_type": "image/jpeg",
            },
        ]
    }

    return message
