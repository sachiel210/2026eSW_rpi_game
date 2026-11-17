NAMES = {
    "me": "나",
    "ely": "엘리",
    "seori": "서리",
    "dohwa": "도화",
    "yeoreum": "여름",
    "yeoul": "여울",
    "eunbit": "은빛",
}

PROLOGUE = [
    (None, None, "우리 학교에 분홍 머리 엘프가 있다는 소문이 돌았다."),
    (None, None, "목격자들을 찾아가 보기로 했다."),
]

ENDING = [
    (None, None, "그때 옥상 문이 열리고 친구들이 도착했다."),
    ("eunbit", "surprised", "와~ 진짜 엘프다!"),
    ("yeoul", "surprised", "...책에서만 보던 게 진짜 있었네"),
    ("ely", "happy", "안녕~ 다들 나 찾느라 고생했지?"),
    ("eunbit", "happy", "다 같이 사진 찍자! 여름이한테 보내 주기로 했거든~"),
    (None, None, "찰칵!"),
    (None, None, "그날 저녁, 단체 대화방에 사진 한 장이 올라왔다."),
    ("ely", "loving", "내일도 학교 구경시켜 줄 거지?♥"),
    ("me", None, "물론이지!"),
    (None, None, "THE END"),
]

TALKS = {
    # 챕터 1
    # 주요인물: 도하
    101: {
        "lines": [
            ("dohwa", "surprised", "엘프? 아, 혹시 분홍 머리?"),
            ("dohwa", "default", "근데 엘프는 왜 찾아?"),
        ],
        "choices": [
            ("엘프에게 하고 싶은 말이 있어", 102),
            ("엘프를 잡아갈 거야", 103),
        ],
    },
    102: {
        "lines": [
            ("dohwa", "happy", "그렇구나! 아까 도서관 쪽으로 가는 거 봤어.")
        ],
        "end": "pass",
    },
    103: {
        "lines": [
            ("dohwa", "angry", "...뭐? 경비 아저씨!")
        ],
        "end": "fail",
    },

    # 챕터 2
    # 주요인물: 은빛
    201: {
        "lines": [
            ("eunbit", "default", "아~ 안녕"),
            ("eunbit", "default", "어디 가?"),
            ("me", None, "분홍 머리 엘프를 찾고있어"),
            ("eunbit", "default", "와~ 정말? 나도 같이 찾아도 돼?")
        ],
        "choices": [
            ("좋아 같이 찾으러 가자", 202),
            ("그건 좀 곤란한데..", 203),
        ],
    },
    202: {
        "lines": [
            ("eunbit", "happy", "와~ 재밌겠다. 근데 어디로 갔는지 알아?"),
            ("me", None, "음.. 잘 모르겠어 일단 강당 쪽으로 가보자"),
        ],
        "end": "pass",
    },
    203: {
        "lines": [
            ("eunbit", "angry", "...서운해"),
        ],
        "end": "fail",
    },

    # 챕터 3
    # 주요인물: 은빛, 서리
    301: {
        "lines": [
            ("eunbit", "surprised", "어? 서리다~"),
            ("seori", "default", "윽..."),
            ("eunbit", "happy", "서리야~ 혹시 핑크색 머리 엘프 못 봤어?"),
            ("seori", "default", "말 걸지 마..."),
            ("eunbit", "angry", "그러지 말고~ 알려줘..."),
        ],
        "choices": [
            ("제발 알려줘! 부탁이야", 302),
            ("어차피 모르지?", 303),
        ],
    },
    302: {
        "lines": [
            ("seori", "default", "...아까 기숙사 쪽으로 가더라"),
            ("eunbit", "happy", "고마워 서리야~"),
        ],
        "end": "pass",
    },
    303: {
        "lines": [
            ("seori", "angry", "...안 알려줄거야")
        ],
        "end": "fail",
    },

    # 챕터 4
    # 주요인물: 은빛, 여름
    401: {
        "lines": [
            ("yeoreum", "surprised", "오 안녕? 어딜 그렇게 급하게 가?"),
            ("me", None, "여름아 혹시 엘프 못 봤어?"),
            ("eunbit", "default", "핑크색 엘프야~!"),
            ("yeoreum", "default", "엘프... 핑크색... 아 생각났다!"),
            ("yeoreum", "happy", "후후... 근데 공짜로 알려줄 수는 없지"),
            ("yeoreum", "default", "편의점, 학생식당중에 어디로 갔게?"),
        ],
        "choices": [
            ("정답! 편의점", 402),
            ("정답! 학생식당", 403),
        ],
    },
    402: {
        "lines": [
            ("yeoreum", "happy", "정답~ 어서 가봐"),
            ("yeoreum", "happy", "찾으면 사진 보내줘!"),
        ],
        "end": "pass",
    },
    403: {
        "lines": [
            ("yeoreum", "default", "땡~ 아쉽게도 기회는 한 번이었습니다~")
        ],
        "end": "fail",
    },

    # 챕터 5
    # 주요인물: 도하, 여울, 엘리
    501: {
        "lines": [
            ("yeoul", "surprised", "오 오랜만"),
            ("me", None, "엘프! 엘프 못 봤어?"),
            ("eunbit", "angry", "아까 여름이가 편의점에 있다고 했는데..."),
            ("yeoul", "default", "엘프?"),
            ("yeoul", "default", "너희들 책을 너무 많이 읽은 거 아냐?"),
            ("yeoul", "default", "그리고 엘프가 있다고 쳐"),
            ("yeoul", "default", "그 엘프가 우리 학교에 올 일도 없잖..."),
            (None, None, "그때 우리 앞으로 분홍색 엘프가 빠르게 지나간다"),
            ("ely", "default", "...앗"),
            ("me", None, "엘프다!!!"),
        ],
        "end": "pass",
    },

    # 챕터 6-1
    # 주요인물: 도하, 여울, 엘리
    611: {
        "lines": [
            ("yeoul", "surprised", "분명 학생회관으로 갔는데... 어디갔지?"),
            ("me", None, "놓쳤어.. 바로 앞에 있었는데"),
            ("eunbit", "default", "멀리 가지는 못했을거야!"),
        ],
        "choices": [
            ("나눠서 찾아보자! 내가 3층을 찾아볼게", 612),
            ("다같이 1층을 찾아보자!", 613),
        ],
    },
    612: {
        "lines": [
            ("eunbit", "happy", "그럼 나랑 여울이는 1, 2층을 찾아볼게~"),
            ("yeoul", "default", "찾으면 연락해"),
        ],
        "end": "pass",
    },
    613: {
        "lines": [
            (None, None, "10분 후"),
            ("eunbit", "angry", "아무래도 다른 곳으로 간 것 같아..."),
        ],
        "end": "fail",
    },

    # 챕터 6-2
    # 주요인물: 도하, 여울, 엘리
    621: {
        "lines": [
            ("ely", "default", "..."),
            ("me", None, "(친구들에게 연락한다)"),
            ("me", None, "3층에 엘프가 있어!"),
            ("eunbit", "default", "금방 갈게~"),
            ("yeoul", "default", "알았어 바로 갈게"),
            ("ely", "default", "~"),
            ("me", None, "잠시만 기다려!"),
            (None, None, "엘프는 옥상으로 도망갔다")
        ],
        "end": "pass",
    },

    # 챕터 6-3
    # 주요인물: 도하, 여울, 엘리
    631: {
        "lines": [
            ("ely", "default", "안녕~♥ 드디어 날 찾았네~"),
            ("me", None, "넌 누구야? 진짜 엘프야?"),
            ("ely", "happy", "난 엘리~ 진짜 엘프는 처음보지?"),
            ("me", None, "응 처음 봐"),
        ],
        "choices": [
            ("우리 학교에는 왜 왔어?", 632),
            ("왜 계속 도망간거야?", 633),
        ],
    },
    632: {
        "lines": [
            ("ely", "default", "음~ 난 사람을 정말 좋아하거든"),
            ("ely", "happy", "그래서 사람들이 다니는 '대학교'라는 곳이 궁금했어"),
            ("ely", "surprised", "근데 다들 날 보면 사진만 찍고 가 버리더라"),
            ("ely", "loving", "끝까지 쫓아온 건 네가 처음이야♥"),
            ("me", None, "아, 맞다. 너한테 하고 싶은 말이 있었어"),
            ("ely", "surprised", "나한테?"),
            ("me", None, "우리 학교에 온 걸 환영해!"),
        ],
        "end": "pass",
    },
    633: {
        "lines": [
            ("ely", "surprised", "도망? 난 술래잡기 하고 있었는데?"),
            ("ely", "default", "술래가 그런 걸 물어보면 재미없잖아~"),
            ("ely", "happy", "그럼 처음부터 다시! 이번엔 더 잘 숨을게~♥"),
            (None, None, "엘리는 바람처럼 사라졌다..."),
        ],
        "end": "fail",
    },

}