# 한강의 저녁 열차 관리

[프로필](./README.md)에는 [한강의 저녁 열차](./assets/han-river.svg) 한 장을 표시합니다. 외부 이미지나 스크립트 없이 동작하며 기기의 동작 줄이기 설정을 따릅니다.

GitHub Actions의 **Update profile art**가 매일 한국 시간 15시 17분에 실행되도록 설정돼 있습니다. 실행 시각은 GitHub 사정에 따라 늦어질 수 있습니다. 수동 갱신은 **Run workflow**로 시작합니다.

[공개 기여 달력](./data/contributions.json)의 날짜를 큰 건물 14채의 창문에 배치합니다. 화면 왼쪽부터 일주일에 한 열씩 쓰고 같은 주의 날짜는 위에서 아래로 채웁니다. 한 칸은 하루입니다. 기여 건수가 0건이면 불이 꺼집니다. 1건, 6건, 16건, 35건, 75건부터 차례로 더 밝고 따뜻한 색을 씁니다. 마지막 주의 빈 칸은 그대로 둡니다. 뒤쪽의 작은 건물과 도로의 불빛은 배경입니다.

노을이 지고 밤이 깊어졌다가 다시 밝아지는 과정이 24초마다 반복됩니다. 한강과 남산을 모티프로 그린 상상 속 풍경으로, 실제 시각이나 열차 운행과는 무관합니다.

## 로컬 실행

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/fetch_contributions.py
.venv/bin/python scripts/render_han.py
```

저장된 기록으로 다시 그리려면 `fetch_contributions.py` 단계를 건너뜁니다. 새 그림을 확인한 뒤 `assets/han-river.svg`, `assets/han-river-still.svg`, `data/contributions.json`을 함께 커밋합니다.

하늘 숲, 블랙홀 표지, 궤도 달력과 정보 카드는 보관용으로 남겨뒀습니다. 한강 풍경과 공개 기여 데이터만 자동 갱신합니다.

## 이전 ASCII 초상화 변경

`assets/avatar.png`를 원하는 사진으로 교체한 뒤 아래 명령을 실행합니다.
사진 전처리는 로컬에서만 실행하며, 매일 실행되는 워크플로에는 이미지 모델이 필요 없습니다.

```sh
.venv/bin/python -m pip install -r scripts/portrait-requirements.txt
.venv/bin/python scripts/prep_photo.py
.venv/bin/python scripts/make_ascii_svg.py
```

`assets/source-prepped.png`와 `karl-ascii.svg`도 함께 커밋합니다.
애니메이션은 한 번 재생한 뒤 멈추며, 기기의 동작 줄이기 설정에서는 정지 화면을 표시합니다.

기존 ASCII 초상화는 [Avi Vashishta의 제작 가이드](https://www.avivashishta.com/blog/build-animated-github-profile-readme)를 참고했습니다.
