import time

def game_first_blood():
    print("퍼스트 블러드!")

def game_Double_kill():
    print("더블 킬!")

def game_Triple_Kill():
    print("트리플 킬!")

def game_Quadra_Kill():
    print("쿼트라 킬!")

def game_Penta_Kill():
    print("펜타킬!")

def game_reach_message():
    print("미쳐 날뛰고 있습니다!")

def game_massacre_message():
    print("학살 중입니다!")

def game_subdue_message():
    print("제압되었습니다!")

def game_ace():
    print("마무리!")
    
class Battle:
    def __init__(self, nickname, is_ally):
        self.nickname = nickname
        self.is_ally = is_ally
        self.name = "uuu"
        if self.is_ally:
            print("{0}가 {1}를 처치했습니다!".format(self.nickname, self.name))
        else:
            print("{0}가 {1}에 의해 처치되었습니다!".format(self.nickname, self.name))

Battle("ggg", True)



    





























