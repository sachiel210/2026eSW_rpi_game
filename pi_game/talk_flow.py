from scenes.choice_scene import ChoiceScene
from portraits import last_portrait

from story import TALKS
from scenes.talk_scene import TalkScene


def start_talk(talk_id, pass_scene, fail_scene):
    talk = TALKS[talk_id]

    if "choices" in talk:
        face = last_portrait(talk["lines"])
        after = ChoiceScene(talk["choices"], face, pass_scene, fail_scene)
    elif "next" in talk:
        after = start_talk(talk["next"], pass_scene, fail_scene)
    elif talk["end"] == "fail":
        after = fail_scene
    else:
        after = pass_scene

    return TalkScene(talk["lines"], after)