from app.logs.mask import mask


def test_mask_email_and_phone():
    text = "홍길동 hong.gd@example.co.kr 010-1234-5678 / 01098765432 로 연락"
    assert mask(text) == "홍길동 [이메일] [전화번호] / [전화번호] 로 연락"


def test_mask_leaves_plain_text():
    assert mask("연차는 15일입니다") == "연차는 15일입니다"
