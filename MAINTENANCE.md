# 프로필 관리

프로필 소개와 프로젝트 링크는 [README.md](./README.md)에서 수정합니다. 첫 그림은 [블랙홀과 산등성이](./assets/event-horizon.svg), 두 번째 그림은 [기여도 달력](./contrib-heatmap.svg)입니다. 두 그림은 외부 이미지나 스크립트에 의존하지 않고, 동작 줄이기 설정에 맞춰 애니메이션을 멈춥니다.

## 기여도 달력

잔디와 활동 통계는 GitHub에 공개되는 프로필 캘린더를 사용합니다.
매일 한국 시간 15:17에 갱신을 요청하며, GitHub 사정에 따라 실행이 늦어질 수 있습니다.
Actions의 **Update profile art → Run workflow**로 수동 실행할 수도 있습니다.
별도의 개인 토큰이나 외부 통계 서비스는 사용하지 않습니다.

달력 날짜와 건수는 [공개 데이터](./data/contributions.json)를 그대로 사용합니다. 주간 광선은 일요일부터 토요일까지의 합계를 기간 내 최대 주간 합계에 맞춰 표시합니다. 기여가 없는 주에는 광선이 없습니다. 하루 타일은 0건, 1~9건, 10~29건, 30~59건, 60~99건, 100건 이상으로 나눕니다. 100건 이상인 날에는 별이 뜹니다. 색 구간은 이 그림에 맞춰 정했습니다. 날짜 범위의 시작과 끝은 UTC로 표기합니다.

## 로컬 실행

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/fetch_contributions.py
.venv/bin/python scripts/render_heatmap_svg.py
.venv/bin/python scripts/make_info_card.py
```

기존 스냅샷을 유지하려면 fetch_contributions.py 단계를 건너뜁니다. profile.json과 info-card.svg는 이전 정보 카드를 위한 파일로 남겨뒀습니다.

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
