# Streamlit Lab

기초 5차시에서 짧은 코드를 따라 쓰고 프로젝트 10차시에서 직접 앱을 완성합니다. 처음이라면 기초 01부터 시작하세요.

**[강의 사이트 파일](docs/index.html)** · [프로젝트 소스](projects) · [Streamlit 공식 문서](https://docs.streamlit.io/)

저장소의 Code → Download ZIP으로 내려받고 압축을 푼 뒤 `docs/index.html`을 브라우저에서 여세요. GitHub 파일 보기 화면에서는 소스가 표시됩니다. 각 차시에는 개념 설명, 제작 단계, 전체 소스, 완성 확인, 도전 과제와 해설 퀴즈 10문항이 있습니다. 전체 150문항입니다.

## 실습 환경

Python 3.12 환경에서 검증했습니다. 저장소 루트에서 실행하세요.

```sh
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS / Linux에서는 위 활성화 명령 대신 아래 줄을 사용합니다.
# source .venv/bin/activate
python -m pip install -r projects/requirements.txt
python -m streamlit run basics/01.py
```

Windows에서 활성화 스크립트를 실행할 수 없다면 설치와 실행 명령의 python 대신 `.venv\Scripts\python.exe`를 사용하세요. 실행 중인 서버는 Ctrl+C로 종료합니다. 각 프로젝트는 가상 자료로 독립 실행되며 API 키가 필요하지 않습니다.

## 1부 · 기초 5차시

각 차시에서 새 practice.py 파일에 세 단계의 코드를 차례로 추가하고 실행 결과를 예측하세요. 완성 예제는 아래에서 확인할 수 있습니다.

|차시|실습|배우는 내용|
|---|---|---|
|1|[첫 화면](basics/01.py)|import, title, write, caption|
|2|[인사말](basics/02.py)|변수, text_input, 문자열|
|3|[간식값](basics/03.py)|number_input, slider, metric|
|4|[준비물](basics/04.py)|리스트, selectbox, 조건문, checkbox|
|5|[신청 미리 보기](basics/05.py)|button, stop, container, 재실행|

## 2부 · 프로젝트 10차시

첫 프로젝트 실행 명령은 `python -m streamlit run projects/01.py`입니다.

|차시|완성 프로젝트|핵심 주제|
|---|---|---|
|1|[동아리 명함](projects/01.py)|입력과 출력|
|2|[축제 예산 계산기](projects/02.py)|반응형 계산과 배치|
|3|[숫자 탐정](projects/03.py)|세션 상태와 폼|
|4|[도서 검색대](projects/04.py)|데이터프레임과 필터|
|5|[교실 온도 관측소](projects/05.py)|시계열과 시각화|
|6|[걸음 수 CSV 클리닉](projects/06.py)|업로드와 데이터 검증|
|7|[독서 목표 실험실](projects/07.py)|표 편집과 진행률|
|8|[주사위 확률 실험실](projects/08.py)|캐시와 재현성|
|9|[수업 도우미 채팅](projects/09.py)|대화 인터페이스|
|10|[학교 전력 리포트](projects/10.py)|여러 페이지와 배포|

## 수업 운영

한 차시를 50분으로 잡으면 개념과 결과 예측 10분, 직접 구현 20분, 경계값 확인과 확장 10분, 퀴즈 10분으로 나눌 수 있습니다. 완성 화면, 테스트 입력과 결과, 수정한 코드를 제출물로 활용하세요.

퀴즈는 모두 풀면 점수와 무관하게 완료로 표시됩니다. 전체 시험의 최고점만 브라우저에 저장하며 오답 재도전은 별도 연습입니다. 저장소 접근이 제한된 환경에서는 진도가 유지되지 않을 수 있습니다. 중앙 성적 수집은 하지 않습니다.

## 게시와 관리

- GitHub Pages에서 정적 강의를 제공하려면 병합 후 Settings → Pages에서 배포 소스를 Deploy from a branch, 브랜치를 master, 폴더를 /docs로 선택합니다. 비공개 저장소는 요금제와 게시 권한을 확인하세요. 사이트의 공개 범위도 별도로 확인해야 합니다.
- Pages는 파이썬 서버를 실행하지 않습니다. 앱을 온라인에서 공유하려면 [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud)에서 각 projects/NN.py를 진입 파일로 선택합니다. 실습용 의존성은 같은 폴더의 requirements.txt에 있습니다.
- 프로젝트 변경 후 `python sync_examples.py`로 강의에 포함된 코드를 갱신하고 `python tests/check_apps.py`로 15개 앱을 검사하세요. 강의 및 문제는 docs/basics.js와 docs/lessons.js에서 수정합니다. 문항 배열의 순서는 질문, 정답, 오답 두 개, 해설입니다. 화면에서 보기는 무작위로 섞입니다.
- 기존 루트 예제와 STEAM 실험, 데이터베이스 코드는 보존했습니다. 새 과정의 설치 및 실행 검증 범위는 basics와 projects 폴더입니다.
