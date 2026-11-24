from PIL import ImageFont
from scenes.scene import Scene
from settings import W, H, FONT_PATH, BOLD_FONT_PATH
from story import NAMES
from portraits import portrait

FONT = ImageFont.truetype(FONT_PATH, 14)
NAME_FONT = ImageFont.truetype(BOLD_FONT_PATH, 14)

# 대화창 크기
BOX = (6, 148, 233, 233)
# 텍스트 폭
TEXT_W = 208

def wrap(pen, text, max_w):
    # 대사를 max_w 에 맞춰 여러 줄로 나눔 (띄어쓰기 기준)
    rows = []
    row = ""

    # 띄어 쓰기 기준으로 단어 분리
    for word in text.split(" "):
        if row == "":
            test = word
        else:
            test = row + " " + word

        # 줄바꿈
        if pen.textlength(test, font=FONT) <= max_w:
            row = test
        else:
            rows.append(row)
            row = word

    # 각 문장 전달
    rows.append(row)
    return rows

def draw_background(img, pen, face):
    # 배경, 캐릭터 얼굴, 빈 대화창
    pen.rectangle((0, 0, W - 1, H - 1), fill=(15, 10, 20))
    if face is not None:
        face_name, face_expression = face
        pic = portrait(face_name, face_expression)

        # 실제 이미지 붙이기ChoiceScene
        img.paste(pic, (45, 4), pic)
    pen.rectangle(BOX, fill=(25, 20, 40), outline=(200, 170, 200), width=2)

class TalkScene(Scene):
    def __init__(self, lines, next_scene):
        self.lines = lines
        self.next_scene = next_scene
        self.index = 0
        self.face = None
        self.set_face()

    def set_face(self):
        # 어떤 이미지를 화면에 띄울지 정해주는 매서드
        who, expression, text = self.lines[self.index]
        if who is None:
            self.face = None
        elif who != "me":
            self.face = (who, expression)

    # A 누르면 다음 장면으로 이동
    def handle(self, name):
        if name == "A":
            self.index += 1
            if self.index >= len(self.lines):
                return self.next_scene
            self.set_face()
        return self

    def draw(self, img, pen):
        who, expression, text = self.lines[self.index]

        draw_background(img, pen, self.face)

        pen.rectangle(BOX, fill=(25, 20, 40), outline=(200, 170, 200), width=2)

        if who is None:
            y = 160

        else:
            pen.text((16, 154), NAMES[who], font=NAME_FONT, fill=(255, 220, 120))
            y = 176

        for row in wrap(pen, text, TEXT_W):
            pen.text((16, y), row, font=FONT, fill=(255, 255, 255))
            y += 18