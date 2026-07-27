def playRPS():

    # 세 가지 요소 랜덤 호출
    import random

    choices = ["가위", "바위", "보"]
    total = 0           # 시행 횟수
    maxTry = 5          # 진행 횟수 제한
    cnt = [0, 0, 0]     # 승점 계산 요소

    print("\n총 다섯 판으로 이루어진 가위바위보 게임입니다.\n")
    input()
    print(" 가위 ! 바위 ")
    while True:
        total += 1
        com_choice = random.choice(choices)
        user_choice = input("보 ! (입력해주세요)\n")
# 입력 에러 방지 ; ** 유효성 검사 ! **
        if user_choice not in choices:
            print("\n급하셨군요? 내용을 확인하시고 다시 입력해주세요.")
            continue
# dict의 키:벨류를 이용, 유저의 입력값= key값
        win = {"가위": "보", "바위": "가위", "보": "바위"}

        if user_choice == com_choice:
            print(" 같은 걸 내셨군요.\n")
            cnt[0] += 1

# win[key] = 해당 키의 value를 호출, 그 값과 컴이 낸 값이 같다면 유저 승
        elif win[user_choice] == com_choice:
            print(" 이기셨습니다.\n")
            cnt[1] += 1
        else:
            print(" 지셨네요.\n")
            cnt[2] += 1

# 최종 점수 계산
        if total >= maxTry:
            winAvg = cnt[1] / maxTry *100
            print(f" 총 {maxTry}판 중 {cnt[1]} 승 {cnt[0]} 무 {cnt[2]} 패, 승률 {winAvg}%.")
            break

