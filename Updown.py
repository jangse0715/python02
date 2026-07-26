
def playUpDown():
    import random

    print('''
    업다운 게임을 시작합니다.
    "please press button"''')
    input()

    # 컴퓨터가 정답 뽑기
    com_choice = random.randint(1, 100)
    print(" 컴퓨터가 1~100 사이의 숫자를 정했습니다.")

    # 유저가 정답 맞추기 + 시도 횟수 알림 + 힌트주기
    cnt = 0

    while True:
        cnt += 1
        user_choice = int(input("\n 숫자를 입력하세요.\n"))
        diff = abs(user_choice - com_choice)
        if user_choice == com_choice:
            print(f" 정답 !!!\n 총 {cnt}번만에 맞추셨어요.")
            break

        if diff <= 3:
            print("아주 가까워요! 🔥")
        elif diff <= 8:
            print("가까워졌어요.")
        else:
            print("많이 멀어요.")

        if user_choice < com_choice:
            print(" UP !!")
        elif user_choice > com_choice:
            print(" DOWN !!")

