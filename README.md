# Without Within 2 비공식 한국어 패치 v1.0.0

개인이 만든 무료·비영리 팬 한국어 패치입니다.
원작자 InvertMouse와 공식 배포처가 제작하거나 승인한 공식 제품이 아닙니다.
게임 및 원작 관련 권리는 해당 권리자에게 있습니다.

> 게임 본편이 필요합니다. Steam에서 정품을 구매해 주세요.

## 원작 게임

InvertMouse가 만든 「Without Within」의 후속작입니다. 빈티가 멜버른의 서예 행사에서 동경하던 세계적인 서예가 엑셀리아를 만나러 가는 이야기로, 선택지 없는 키네틱 노벨입니다. 이야기 중간에 멜버른 실제 장소를 찍은 영상 링크(선택)가 나옵니다.

## 번역 범위

- 본편 대사 전체 (Ren'Py 번역 블록 836개)
- 메뉴·화면 문구
- 한글로 다시 그린 메뉴 그림, 설정 화면의 "한국어" 버튼
- 한글 글꼴: 나눔고딕, 나눔고딕 ExtraBold (SIL Open Font License)
  - `tl/korean/assets/fonts/impact.ttf`는 원래 게임의 Impact 글꼴 자리를 대신하는 **나눔고딕 ExtraBold**입니다(파일 이름만 바꿈).

게임을 켜면 바로 한국어로 시작합니다. 설정 화면에서 다른 언어로 바꿀 수도 있습니다.

## 번역 방식

이 패치의 번역은 AI(Claude)로 만든 뒤, 게임 화면에서 직접 확인하며 고쳤습니다.
어색하거나 틀린 문장이 있으면 Issues로 알려 주세요.

## 지원 환경

- Steam판 (Windows)
- 다른 판매처 판본과 Mac·Linux판은 확인하지 않았습니다.

## 설치

1. [Releases](../../releases/latest)에서 `WithoutWithin2_ko_v1.0.0.zip`을 받습니다.
   (저장소의 [`release/WithoutWithin2_ko_v1.0.0.zip`](release/WithoutWithin2_ko_v1.0.0.zip)과 같은 파일입니다.)
2. 압축 안의 `Without Within 2` 폴더를 Steam 게임 폴더의 **상위 폴더**(`steamapps\common`)에 그대로 덮어씁니다.
   - 게임 폴더: Steam 라이브러리에서 게임 우클릭 → 관리 → 로컬 파일 보기
   - 보통 `C:\Program Files (x86)\Steam\steamapps\common\Without Within 2`
3. 게임을 켜면 한국어로 나옵니다.

### 삭제

Steam에서 게임 우클릭 → 속성 → 설치된 파일 → "게임 파일 무결성 확인" 후,
`game\korean_patch.rpy`와 `game\tl\korean` 폴더를 지우면 원래대로 돌아갑니다.

## 들어 있는 것

| 경로 | 내용 |
|---|---|
| `game/korean_patch.rpy` | 시작할 때 한국어로 맞추는 설정, 설정 화면에 한국어 버튼 추가 |
| `game/tl/korean/` | 번역 대사(`script.rpy`), 화면 문구, 글꼴, 한글 메뉴 그림 |
| `game/assets/images/menu/options_*.png`, `game/tl/chinese_*/…/options_*.png` | 설정 화면에 한국어 버튼을 넣은 그림 |

저장소 구성: `release/`에 설치용 압축, `patch/`에 같은 내용을 풀어 둔 파일이 있습니다.

## 변경 기록

- v1.0.0 — 첫 공개판
