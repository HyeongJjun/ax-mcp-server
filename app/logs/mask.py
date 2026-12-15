import re

_EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")
_PHONE = re.compile(r"01[016789]-?\d{3,4}-?\d{4}")


def mask(text: str) -> str:
    """로그에 남기기 전에 이메일과 휴대폰 번호를 가린다."""
    return _PHONE.sub("[전화번호]", _EMAIL.sub("[이메일]", text))
