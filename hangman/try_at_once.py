

# 한번에 단어 맞추기
class TryAtOnce:
    def __init__(self, hangman_game):
        self.guess_all_list = []
        self.hangman_game = hangman_game
        
        




    def try_at_once(self):
        print("⭐⭐⭐ 특별한 기회 ⭐⭐⭐ ")
        print("지금 정답 맞추기를 시도 후, 틀릴 시 life가 2개 차감됩니다.")
        u = input("시도하시겠습니까? (Y/N) : ").upper()
        if u == "Y" :
            guess_all = input("예상하는 정답 단어를 입력하세요 ! : ")
            for i in range(len(guess_all)):
                self.guess_all_list.append(guess_all[i])

            if guess_all == self.hangman_game.answer : 
                print(f"🎉🎉 대박! 정답입니다ㅎㅎ")
                print(f"life를 {self.hangman_game.life}만큼 남기고 바로 성공하셨네요!")
                print("➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖")
                return True
            else :
                self.hangman_game.life -= 2
                print(f"😭 오답입니다! 다시 차근차근 하나씩 시도해보세요")
                print(f"life가 {self.hangman_game.life-2}로 감소했습니다.")
                print("➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖")
                return False
            
        if u == "N" :
            print("계속 진행합니다.")
            return False
                



