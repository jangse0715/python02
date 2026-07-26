
def playLotto():
    import random

    # 로또 구매 개수
    print('''\n 로또의 행운에 당첨되고 싶으신가요.
      지금 당장 구매하세요 !!!
      "please press button"''')
    input()

    while True:
        lottoRun = int(input(''' 몇 장 긁으시겠어요? (최대 2장까지 가능)
        '''))
        if lottoRun > 2:
            print(" 일단 2장까지만 해보세요.")
            continue
        elif lottoRun == 0:
            print(" 최소 한장은 사셔야죠.")
            continue
        break
        # 로또 번호 추첨(컴퓨터)
    lottoNumber = random.sample(range(1, 46), 6)

    result = []

    for i in range(lottoRun):
        # 예상 번호 입력(유저)
        number = map(int, input("\n 로또 번호 6개를 차례로 입력해주세요.\n").split())
        myNumber = list(number)

        # 번호 비교 & 일치 개수 확인
        match = len(set(lottoNumber) & set(myNumber))

        result.append((myNumber, match))

        # 시행 결과 몰아서 한번에 출력
    print(f"\n 이번 차시 당첨 번호: {lottoNumber}")
    for idx, (myNumber, match) in enumerate(result, 1):
        print(f"\n {idx}번 로또 입력 번호 : {myNumber}")
        print(f" ...... {match}개 일치했네요 !! ")
        # 등수 매기기
        if match == 6:
            print(" 1등 !")
        elif match == 5:
            print(" 2등 !")
        elif match == 4:
            print(" 3등 !")
        elif match == 3:
            print(" 4등 !")
        elif match == 2:
            print(" 5등 !")
        elif match == 1:
            print(" 6등 !")
        else:
            print(" 다음 기회에.. ")





