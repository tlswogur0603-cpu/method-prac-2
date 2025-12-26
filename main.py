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
            
