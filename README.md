# (프로그램 이름을 적으세요)
성적 관리 프로그램

## ① 무엇을 하나요 (What)
성적 csv를 읽어 유효한 점수만 골라냅니다.

## ② 왜 만들었나요 (Why)          ★ AI는 이 칸을 못 씁니다
실제 파일에는 빈 칸, 범위 밖의 점수, 이름 중복 등 다양한 요인들로 인하여 그냥 읽으면 오류가 발생할 수 있기 때문입니다.

## ③ 어떻게 쓰나요 (How)
python -m load_scores scores.csv

# 실행 
python –m pytest

## ⑤ 파일 구성

| 파일 | 하는 일 |
| --- | --- |
| load_scores.py | 함수가 있는 파일 |
| test_load_scores.py | pytest용 파일 |
| *.csv | 데이터 파일 |

## ⑥ 만든 사람 · AI를 어디에 썼는지

<!--
  이름 · 학번, 그리고 AI를 어느 부분에 썼고 무엇을 직접 판단했는지 적으세요.
  커밋 메시지에 넣은 Assisted-by: 줄과 내용이 맞아야 합니다.
-->

- 만든 사람 : 이하민(2019180092)
- AI를 쓴 곳 :load_scores.py
- Assisted-by : GitHub Copilot
- 내가 직접 판단한 것 :경계값의 테스트가 맞는지 결과 확인

## 라이선스
MIT License (LICENSE 파일 참고)
