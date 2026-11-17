# 데이터 클래스 형태로 각 스테이지 저장

class Stage:
    def __init__(self, layout, moves, npc = None, talk = None):
        # 맵(행렬 형태로 저장)
        # P: Player 시작 위치
        # #: 통과 불가능한 벽
        # .: 빈 공간
        self.layout = layout

        # 한 스테이지에 움직일 수 있는 턴
        self.moves = moves

        # 각 스테이지 끝에서 나오는 npc
        self.npc = npc

        # 클리어 후 나오는 스토리 번호
        self.talk = talk

# 참고용
# P: player
# R: Rock
# M: Monster
# T: ToggleSpike(시작 시 가시 튀어나옴)
# t: ToggleSpike(시작 시 가시 들어감)
# S: Spike(고정 가시)
# #: Wall
# K: key
# L: Lock

STAGES = [
    Stage(
        layout = [
            "P.####..",
            "..####..",
            ".R#..##.",
            "R.R....R",
            "#..RR.R.",
            "R.#.##..",
            ".R..#..G",
        ],
        moves = 20,
        talk = 101
    ),

    Stage(
        layout = [
            "P.#.MM..",
            ".#...#..",
            "R.#M..#R",
            ".#.M..#.",
            "..MR..#.",
            ".R###.#.",
            ".#...M.G",
            ],
        moves = 22,
        talk = 201
    ),

    Stage(
        layout = [
            "P.S#R.R#",
            "...S##S#",
            "S.#S#..S",
            ".#.SR.S.",
            ".....#..",
            ".#.SR#S#",
            "S....#SG"
        ],
        moves = 24,
        talk = 301
    ),

    Stage(
        layout = [
            "P..#.#..",
            ".##.....",
            "T#R...t#",
            "..T#t.t.",
            "TT.##.#t",
            "R.T#.t#.",
            "#T.tR.#G"
            ],
        moves = 24,
        talk = 401
    ),

    Stage(
        layout = [
            "P....R..",
            ".R##...#",
            "MM...###",
            ".#....M#",
            "#.#.R#.R",
            ".#...#.#",
            "K....RLG"
            ],
        moves = 29,
        talk = 501
    ),

    Stage(
        layout = [
            "P..##S.#",
            ".tM#.#..",
            "#...#.R.",
            ".S..#..#",
            "RMt#MT..",
            "R#.RRMR.",
            "S#t..T#G"
            ],
        moves = 20,
        talk = 611
    ),

    Stage(
        layout = [
            "P.##RST.",
            "..#T..#.",
            "t#tRTt..",
            "S#RT##M.",
            "M.#M..#.",
            "ST..t##.",
            "R..#R.tG"
            ],
        moves = 28,
        talk = 621
    ),

    Stage(
        layout = [
            "P.S#T.#T",
            ".T.t.#..",
            "SR.M..t.",
            "RR.##t..",
            "##.M.#t.",
            ".M.#S#.#",
            "R#RKT#LG"
            ],
        moves = 37,
        talk = 631
    ),
]