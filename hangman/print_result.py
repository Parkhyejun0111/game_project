

class PrintResult :
    def __init__(self,hangman_game):
        self.hangman_game = hangman_game
    
    def print_result(self):
        if self.hangman_game.guess in self.hangman_game.not_used:
        
            self.hangman_game.not_used.remove(self.hangman_game.guess)
            self.hangman_game.already_used.append(self.hangman_game.guess)


        print(self.hangman_game.guess_answer) # 현재 채워진 진행 상황
        print("")
        print("사용한 알파벳 리스트 : ")
        print(f"{self.hangman_game.already_used}")
        print("사용 가능 알파벳 리스트 : ")
        print(self.hangman_game.not_used)
        print(f"남은 기회는 {self.hangman_game.life}번 입니다.")
        print("➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖")

                    
    
