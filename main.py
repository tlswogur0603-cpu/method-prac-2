class 은행계좌:
    def __init__(self, 주인, 잔액):
        self.주인 = 주인
        self.잔액 = 잔액

    def 잔액확인(self):
        print(f"{self.주인}님의 현재 잔액은 {self.잔액}원 입니다.")