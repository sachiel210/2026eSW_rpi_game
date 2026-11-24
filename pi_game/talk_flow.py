from scenes.choice_scene import ChoiceScene
from portraits import last_portrait

from story import TALKS
from scenes.talk_scene import TalkScene


def start_talk(talk_id, pass_scene, fail_scene):
    talk = TALKS[talk_id]

    # 선택지가 있는 장면인지 확인
    if "choices" in talk:
        face = last_portrait(talk["lines"])
        # 선택 분기로 이동
        after = ChoiceScene(talk["choices"], face, pass_scene, fail_scene)
    elif "next" in talk:
        after = start_talk(talk["next"], pass_scene, fail_scene)
    elif talk["end"] == "fail":
        after = fail_scene
    else:
        after = pass_scene

    # 스테이지 클리어 후 스토리 출력
    return TalkScene(talk["lines"], after)