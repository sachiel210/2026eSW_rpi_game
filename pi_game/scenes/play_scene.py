from talk_flow import start_talk
from scenes.game_over_scene import GameOverScene
from scenes.talk_scene import TalkScene
from story import ENDING

from scenes.scene import Scene
from game_map import GameMap
from player import Player
from settings import W, H, DIRECTION
from stages import STAGES, CHOSEN

class PlayScene(Scene):
    def __init__(self, index):
        self.index = index
        self.stage = STAGES[index]
        self.layout, self.max_moves = self.stage.maps[CHOSEN[index]]
        self.reset()

    def reset(self):
        # 게임 맵 초기화
        self.game_map = GameMap(self.layout)

        # 장애물 상태 초기화
        self.obstacles = self.game_map.obstacles

        # 플레이어 초기화
        self.player = Player(self.game_map.player_start)

        # 턴 수 초기화
        self.moves = self.max_moves

        # 게임 클리어 여부 초기화
        self.clear = False
        self.game_over = False

    def end_turn(self, cost, position):
        for ob in self.obstacles:
            ob.next_turn()

            # 가시 밟은지 확인하고 코스트 계산
            if ob.passable and ob.position == position:
                cost += ob.step_cost()

        self.moves -= cost
        if self.player.position == self.game_map.goal:
            self.clear = True
        elif self.moves <= 0:
            self.game_over = True

    # 막힌 공간인지 확인 (바위를 밀어 넣지 못하는 공간)
    # rock, monster에 매서드를 통으로 넘기고 사용함
    def is_blocked(self, position):
        if self.game_map.is_wall(position):
            return True

        for ob in self.obstacles:
            if not ob.passable and ob.position == position:
                return True
        if position == self.game_map.goal:
            return True
        return False

    # 가는 길에 장애물이 있는지 확인
    # position은 현재 플레이어 위치가 아니라 가기 위해서 미리 계산한 지점
    # 계산된 지점으로 갈 수 있는지 확인
    # passable을 이용해 지나갈 수 있는 장애물인지도 확인

    # 만약 이동할 자리에 장애물이 있고, 그 장애물이 통과 불가능한 장애물이면 해당 장애물 객체를 반환
    def blocking_at(self, position):
        for ob in self.obstacles:
            if not ob.passable and ob.position == position:
                return ob
        return None

    # 게임 루프: 눌린 버튼 확인하고 상황에 맞는 동작
    def handle(self, name):
        # 클리어 했을 때의 동작
        if self.clear and name == "A":
            if self.index + 1 < len(STAGES):
                pass_scene = PlayScene(self.index + 1)
            else:
                from scenes.title_scene import TitleScene
                # 엔딩으로 이동
                pass_scene = TalkScene(ENDING, TitleScene())

            fail_scene = GameOverScene(PlayScene(self.index))
            
            # 다음 스토리 출력
            return start_talk(self.stage.talk, pass_scene, fail_scene)

        # 클리어 안 했을 때의 동작
        if name in DIRECTION and not self.clear and not self.game_over:

            # target: 플레이어가 움직이고자 하고자 하는 위치
            target = self.player.next_position(DIRECTION[name])
            cost = 0
            
            if not self.game_map.is_wall(target):

                # 막힌 공간이면 코스트만 소비 (벽 제외)
                ob = self.blocking_at(target)

                # 장애물 발로 차기 (바위, 몬스터)
                if ob:
                    cost = ob.kick(DIRECTION[name], self.is_blocked, self.player)

                # 벽이 아니고, 막히지 않았으면 플레이어 이동
                else:
                    self.player.position = target
                    cost = 1
                    if target == self.game_map.key:
                        self.player.has_key = True
                        self.game_map.key = None

            alive_obstacles = []
            for ob in self.obstacles:
                if ob.alive:
                    alive_obstacles.append(ob)
            self.obstacles = alive_obstacles

            if cost > 0:
                self.end_turn(cost, self.player.position)

        elif name == "B":
            from scenes.pause_scene import PauseScene
            return PauseScene(self)

        return self

    def draw(self, img, pen):
        # 1. 맵 그리기
        pen.rectangle((0, 0, W - 1, H - 1), fill = (15, 10, 20))
        self.game_map.draw(pen)

        pen.text((8, 10), "MOVES " + str(self.moves), fill = (255, 255, 255))

        # 2. 키 그리기
        if self.player.has_key:
            self.game_map.draw_key(pen, (80, 4, 101, 25), (15, 10, 20))

        # 3. 통과 가능 장애물 그리기
        for ob in self.obstacles:
            if ob.passable:
                ob.draw(pen, self.game_map.cell_box)

        # 4. 통과 불가능 장애물 그리기
        for ob in self.obstacles:
            if not ob.passable:
                ob.draw(pen, self.game_map.cell_box)

        # 5. 플레이어 그리기
        self.player.draw(pen, self.game_map.cell_box)

        # 스테이지 통과, 실패 시 출력
        if self.clear:
            pen.text((150, 10), "CLEAR!", fill = (255, 255, 255))
        elif self.game_over:
            pen.text((150, 10), "FAIL", fill = (255, 255, 255))
