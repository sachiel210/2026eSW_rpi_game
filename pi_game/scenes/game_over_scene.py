from PIL import ImageFont
from scenes.scene import Scene
from settings import W, H, FONT_PATH, BOLD_FONT_PATH

TITLE_FONT = ImageFont.truetype(BOLD_FONT_PATH, 28)
FONT = ImageFont.truetype(FONT_PATH, 16)


class GameOverScene(Scene):
    def __init__(self, retry_scene):
        self.retry_scene = retry_scene

    # A 누르면 다시 시작
    def handle(self, name):
        if name == "A":
            return self.retry_scene

        # 자기 자신 반환
        return self

    # 게임 오버 화면 그리기
    def draw(self, img, pen):
        pen.rectangle((0, 0, W - 1, H - 1), fill=(40, 5, 10))
        pen.text((W // 2, 100), "BAD END", font=TITLE_FONT, fill=(230, 60, 70), anchor="mm")
        pen.text((W // 2, 150), "A: 스테이지 다시 하기", font=FONT, fill=(255, 255, 255), anchor="mm")