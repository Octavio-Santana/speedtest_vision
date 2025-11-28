from http import HTTPStatus


def test_analyze_vision_ocr_speedtest_sucess(client, files):
    response = client.post(
        '/vision/ocr-speedtest', files=files
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "download": 495.73,
        "upload": 198.07,
        "ping": 3,
    }
