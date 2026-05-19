from .config import TRUE_ID, TRUE_PW, WORDS,LIFE
from .login_manager import LoginManager
from .add_words import Addwords
from .choose_level import ChooseLife
from .hangman_game import HangManGame
from .ranking_board import RankingBoard


import random


# 앱실행
class App:
    def __init__(self):
        self.answer = ""
        self.life = 0
        self.hangman_game = HangManGame()
        self.login_manager = LoginManager()
        self.add_words = Addwords()
        self.choose_level = ChooseLife()
        self.ranking_board = RankingBoard()


    def print_menu(self):
        print()
        print( " ================================================= ")
        print("🎯 1 : 게임 시작 / 2 : 기록 보기 / 3 : 게임 종료 🎯 ")
        print( " ================================================= ")

    def input_menu(self):
        while True:
            try:
                menu = int(input("메뉴를 선택하세요: "))
                return menu
            except ValueError:
                print("숫자만 입력해주세요.")


    def restart_game(self, result):
        if result is not None:
            nickname, life = result
            self.ranking_board.add_record(nickname, life, self.life)

        kk = input("게임을 다시 시작할까요?(Y/N) : ").upper()
        if kk == "Y":
            print("게임을 다시 시작합니다.")
            return True
        else : 
            print("메뉴화면으로 돌아갑니다.")
            return False



    def run(self):
        if not self.login_manager.login_try2():
            return
        while True:
            # 같은 클래스 내 정의해놓은 메뉴 함수 사용
            self.print_menu()
            menu = self.input_menu()
            while True : 
                if menu == 1 : 
                    # 사용자가 난이도 선택
                    self.life = self.choose_level.choose_level()

                    # 단어리스트 추가 여부 함수 실행
                    print("")
                    a = self.add_words.add_words()
                    self.answer = random.choice(a)

                    # App의 life,answer 값을 HangManGame에게 전달
                    # 여기서 hangman_game 객체는 이미 init에서 생성돼있음 
                    self.hangman_game.answer = self.answer
                    self.hangman_game.life = self.life
                    
                    
                    print("")
                    print(f"➡️  정답 미리보기 : {self.answer}")
                    print("")
                    
                    # hangman_game() 속 함수 실행
                    self.hangman_game.showing_blanks()
                    result = self.hangman_game.really_play_game()

                    # 재시작 여부 묻는 함수 실행(result결과를 받아야 함)
                    self.restart_game(result)


                elif menu == 2:
                    self.ranking_board.show_ranking()

                elif menu == 3:
                    print("프로그램을 종료합니다.")
                    break
                break

        

