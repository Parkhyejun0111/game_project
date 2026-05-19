# 난이도(레벨)설정으로 LIFE 지정
from .config import LIFE

class ChooseLife :
    def __init__(self):
        self.life = LIFE


    def choose_level(self):
        print("난이도 상 = 3 / 중 = 2 / 하 = 1")
        kkk = int(input("게임의 난이도를 선택하세요! : "))
        if kkk == 1 : 
            print("난이도 하! 정답을 맞출 기회 🩷  x 12번을 드려요")
            self.life = 12
        elif kkk == 2 :
            print("난이도 중! 정답을 맞출 기회 🩷  x 10번을 드려요")
            self.life = 10
        else : 
            print("난이도 하! 정답을 맞출 기회 🩷  x 8번을 드려요")
            self.life = 8
            
        return(self.life)
