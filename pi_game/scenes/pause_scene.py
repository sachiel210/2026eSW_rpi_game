from PIL import ImageDraw, ImageFont
from scenes.scene import Scene
from scenes.play_scene import PlayScene
from settings import W, H, FONT_PATH, BOLD_FONT_PATH

TITLE_FONT = ImageFont.truetype(BOLD_FONT_PATH, 22)
MENU_FONT = ImageFont.truetype(FONT_PATH, 18)

# 일시정지 화면

class PauseScene(Scene):
    MENU = ["계속하기", "다시하기", "타이틀로"]

    def __init__(self, play_scene):
        self.play_scene = play_scene
        self.selected_menu = 0

    def handle(self, name):
        if name == "UP":
            self.selected_menu = (self.selected_menu - 1) % len(self.MENU)
        elif name == "DOWN":
            self.selected_menu = (self.selected_menu + 1) % len(self.MENU)
        elif name == "B":
            return self.play_scene
        elif name == "A":
            if self.selected_menu == 0:
                return self.play_scene
            elif self.selected_menu == 1:
                self.play_scene.reset()
                return self.play_scene
            elif self.selected_menu == 2:
                from scenes.title_scene import TitleScene
                return TitleScene()

        return self

    def draw(self, img, pen):
        # 뒷 배경 그리기
        self.play_scene.draw(img, pen)

        # 뒷 배경 흐리게 하기
        translucent = ImageDraw.Draw(img, "RGBA")
        translucent.rectangle((0, 0, W - 1, H - 1), fill=(0, 0, 0, 153))

        # 일시정지 메뉴창 그리기
        pen.rectangle((30, 50, 209, 190), fill=(25, 20, 40), outline=(200, 170, 200), width=2)
        pen.text((W // 2, 82), "일시정지", font=TITLE_FONT, anchor="mm", fill=(255, 255, 255))
        for i, item in enumerate(self.MENU):
            y = 115 + i * 24
            color = (255, 220, 120) if i == self.selected_menu else (150, 140, 170)
            pen.text((W // 2, y), item, font=MENU_FONT, anchor="mm", fill=color)