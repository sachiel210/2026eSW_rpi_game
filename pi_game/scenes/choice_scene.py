from PIL import ImageFont
from scenes.scene import Scene
from scenes.talk_scene import draw_background
from settings import FONT_PATH

FONT = ImageFont.truetype(FONT_PATH, 14)

# 대화에서 선택지 나오는 장면
class ChoiceScene(Scene):
    def __init__(self, choices, face, pass_scene, fail_scene):
        self.choices = choices
        self.face = face
        self.pass_scene = pass_scene
        self.fail_scene = fail_scene
        self.selected = 0

    def handle(self, name):
        if name == "UP":
            self.selected = (self.selected - 1) % len(self.choices)
        elif name == "DOWN":
            self.selected = (self.selected + 1) % len(self.choices)

        # A 누르면 선택지 선택
        elif name == "A":
            from talk_flow import start_talk
            text, next_id = self.choices[self.selected]
            return start_talk(next_id, self.pass_scene, self.fail_scene)
        return self

    def draw(self, img, pen):
        draw_background(img, pen, self.face)

        for i, (text, next_id) in enumerate(self.choices):
            y = 160 + i * 26
            if i == self.selected:
                pen.rectangle((12, y - 4, 227, y + 18), fill=(60, 45, 85))                     # 강조 막대
                pen.polygon([(17, y + 2), (17, y + 12), (24, y + 7)], fill=(255, 220, 120))   # ▶
                color = (255, 220, 120)
            else:
                color = (200, 200, 200)
            pen.text((30, y), text, font=FONT, fill=color)