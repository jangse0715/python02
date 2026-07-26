# 게임 불러오기
from Updown import playUpDown
from RPS import playRPS
from Lotto import playLotto
from Reaction import playReaction

# 메뉴 프로그램 ( while문 안에 조건문 2개, 중첩 while문 1개;조건문 1개 )
while True:
    print("1. 업다운 게임")
    print("2. 가위바위보")
    print("3. 로또 번호 맞추기")
    print("4. 반응속도 테스트 (GUI)")
    print("0. 프로그램 끝내기")

    menu = int(input("메뉴 선택 : "))

    if menu == 1:
        # playUpDown()
        playLast = playUpDown
    elif menu == 2:
        playLast = playRPS
    elif menu == 3:
        playLast = playLotto
    elif menu == 4:
        playLast = playReaction
    elif menu == 0:
        break
    else:
        continue

# 재실행 여부
    playLast()                  # playlast 와 playlast() 의 차이

    is_done = False  # 진행 여부를 가리기 위한 플래그(flag, 깃발) 세우기

    while True:
        print('''
    게임이 종료되었습니다.
    다시 하시겠습니까?
    재시작 : y, 메뉴로 : n, 프로그램 끝내기 : 0 ''')
        replay = input("")
        if replay.lower() == "y":
            playLast()
        elif replay.lower() == "n":
            break
        elif replay == "0":      # 플래그 변수로 "진행 여부"를 표시하기
            is_done = True
            break
        else:
            continue

    if is_done :
        print("\n 프로그램을 종료합니다.")
        break