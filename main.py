class 은행계좌:
    def __init__(self, 주인, 잔액):
        self.주인 = 주인
        self.잔액 = 잔액

    def 잔액확인(self):
        print(f"{self.주인}님의 현재 잔액은 {self.잔액}원 입니다.")

    def 입금(self, 금액):
        self.잔액 += 금액
        print(f"{금액}원이 입금되었습니다. (현재 잔액: {self.잔액}원)")

    def 출금(self, 금액):
        if self.잔액 >= 금액:
            self.잔액 -= 금액
            print(f"{금액}원을 출금했습니다, (현재 잔액: {self.잔액}원)")
        else:
            print("잔액이 부족합니다!")

이름 = input("계좌를 개설할 이름을 입력하세요: ")
초기돈 = int(input("처음 입금할 금액을 입력하세요: "))
내계좌 = 은행계좌(이름, 초기돈)

while True:
    print("\n--- 원하시는 서비스를 선택하세요 ---")
    print("1. 잔액확인  2. 입금  3. 출금  4. 종료")
    선택 = input("번호를 입력하세요: ")

    if 선택 == "1":
        내계좌.잔액확인()   
    elif 선택 == "2": 
        금액 = int(input("입금할 금액: "))
        내계좌.입금(금액)
    elif 선택 == "3":
        금액 = int(input("출금할 금액: "))
        내계좌.출금(금액)
    elif 선택 == "4":
        print("서비스를 종료합니다.")
        break
    else:
        print("잘못된 선택입니다. 번호만 입력해주세요!")