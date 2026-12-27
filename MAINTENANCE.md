# 하늘 숲 관리

[프로필](./README.md)에는 [하늘 숲](./assets/sky-forest.svg) 한 장을 표시합니다. 외부 이미지나 스크립트 없이 동작하며 기기의 동작 줄이기 설정을 따릅니다.

GitHub Actions의 **Update profile art**가 매일 한국 시간 15시 17분에 실행되도록 설정돼 있습니다. 실행 시각은 GitHub 사정에 따라 늦어질 수 있습니다. 수동 갱신은 **Run workflow**로 시작합니다.

[공개 기여 달력](./data/contributions.json)을 왼쪽에서 오른쪽으로 한 주씩, 각 주 안에서는 뒤에서 앞으로 하루씩 배치합니다. 활동량에 따라 땅의 높이와 나무의 크기가 달라집니다. 강에서는 수면의 반짝임이 달라집니다. 달력에 아직 없는 마지막 주의 날짜에는 기여 기록을 넣지 않습니다.

## 로컬 실행

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/fetch_contributions.py
.venv/bin/python scripts/render_forest.py
```

저장된 기록으로 다시 그리려면 `fetch_contributions.py` 단계를 건너뜁니다. 새 그림을 확인한 뒤 `assets/sky-forest.svg`, `assets/sky-forest-still.svg`, `data/contributions.json`을 함께 커밋합니다.

이전 블랙홀 표지, 궤도 달력, 정보 카드 파일은 보관용으로 남겨뒀습니다. 자동 갱신은 하늘 숲과 공개 기여 데이터에만 적용됩니다.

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
