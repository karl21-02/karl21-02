# 프로필 관리

[프로필](./README.md)에는 Junhee Kim과 [PASCAL](https://www.pascal.ai.kr/) 링크, 지난 1년의 기여 파형을 표시합니다. 흰 바탕과 흑백 글자를 모든 테마에서 유지합니다. 화면 폭이 600px 이하면 파형이 이름 아래로 이동합니다. 기기에서 동작 줄이기를 켜면 정지 화면을 불러옵니다.

GitHub Actions의 **Update profile art**는 매일 한국 시간 15시 17분에 실행되도록 설정돼 있습니다. GitHub 사정에 따라 늦어질 수 있습니다. 수동 실행은 **Run workflow**에서 시작합니다.

[공개 기여 달력](./data/contributions.json)을 첫날부터 7일씩 묶고 앞 3일과 뒤 4일의 기여 합계를 구합니다. 마지막 주는 기록이 있는 날짜만 포함합니다. 인접한 값의 가중평균으로 곡선의 진폭을 정합니다. 12초를 주기로 반복하는 움직임은 장식 효과입니다.

## 로컬 실행

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/fetch_contributions.py
.venv/bin/python scripts/render_signature.py
```

저장된 기록으로 다시 그리려면 `fetch_contributions.py` 단계를 건너뜁니다. 새 파형을 확인한 뒤 `assets/monochrome*.svg` 네 파일과 `data/contributions.json`을 함께 커밋합니다.

이전 한강, 하늘 숲, 블랙홀 그림과 생성 코드는 보관용입니다. 자동 갱신은 파형과 공개 기여 데이터에만 적용됩니다.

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
