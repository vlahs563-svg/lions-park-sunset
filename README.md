# lions-park-sunset

노을 지는 야구장 테마. Claude 데스크톱 앱과 모바일 앱의 화면을 바꿉니다.

- 배경: 노을 하늘 아래 파란 관중석, 지붕 위 조명탑, LED 리본 보드
- 응원: 노란 타월 카드섹션 "VAMOS V9"와 "최강삼성", 왼쪽에서 오른쪽으로 지나가는 파도타기
- 색: 블루 메인 색, 노을 주황, 잔디 초록. 다크 모드는 해 진 직후, 라이트 모드는 골든아워
- 말풍선: 내 메시지는 블루 말풍선에 노란 라인
- 사운드(선택): 멀리서 들리는 관중 소리와 풀벌레 소리. 창 제목 표시줄의 스피커 버튼으로 켭니다

구단 로고나 엠블럼은 쓰지 않았습니다.

## 설치

터미널의 Claude Code 프롬프트에서:

```
/plugin install lions-park-sunset --marketplace vlahs563-svg/lions-park-sunset
```

셸에서:

```
claude plugin install lions-park-sunset --marketplace vlahs563-svg/lions-park-sunset
```

`Add marketplace?`가 나오면 `y`, 범위는 user를 고르세요.

데스크톱 앱에서 `/plugin`이 안 될 때: 프롬프트 상자 옆 + → Plugins → Add marketplace에 `vlahs563-svg/lions-park-sunset` 입력 → Add plugin.

## 배경 다시 만들기

`art/gen.py`가 `art/scene.svg`를 만듭니다. 바꾼 뒤 `hooks/scene.ts`에 다시 넣습니다.

```
python3 art/gen.py art/scene.svg
```
