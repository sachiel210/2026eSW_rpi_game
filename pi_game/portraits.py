# NPC 포트레잇
import os
from PIL import Image

# pi_game 위치를 변수로 받는다
HERE = os.path.dirname(os.path.abspath(__file__))

# /home/wookip/pi-game/pi_game/assets
ASSET_DIR = os.path.join(HERE, "assets")

# 원본 이미지 저장
ORIGINALS = {}

# 줄인 이미지 저장
_resized = {}

# 내부 폴더 하나씩 돌아가며 수행
for who in os.listdir(ASSET_DIR):
    # 내부 폴더 이름을 문자열로 받음
    folder = os.path.join(ASSET_DIR, who)

    # 폴더면 true, 파일이면 false
    if not os.path.isdir(folder):
        continue

    # 폴더 안 png 파일 찾아서 하나씩 불러옴
    for file in os.listdir(folder):
        if not file.endswith(".png"):
            continue
        # 이름, 표정으로 분리
        name, expression = file[:-4].split("_", 1)

        # 이미지를 딕셔너리에 담음
        ORIGINALS[(name, expression)] = Image.open(os.path.join(folder, file)).convert("RGBA")

def portrait(name, expression, size=150):
    # 이미지 크기 줄이기 (기본: 150)
    key = (name, expression, size)
    if key not in _resized:
        _resized[key] = ORIGINALS[(name, expression)].resize((size, size), Image.LANCZOS)
    return _resized[key]


def has_portrait(name, expression):
    # 캐릭터가 있는지 검사
    return (name, expression) in ORIGINALS


def last_portrait(lines):
    # 대사 목록에서 마지막으로 얼굴이 나온 사람의 이름, 표정
    for who, expression, text in reversed(lines):
        if who is not None and who != "me":
            return (who, expression)
    return None