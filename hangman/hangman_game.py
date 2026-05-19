from .try_at_once import TryAtOnce
from .print_result import PrintResult


# 게임 실행
class HangManGame : 
    def __init__(self):
        self.answer = ""
        self.life = 0
        self.tries = 0

        self.not_used = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j",
    "k", "l", "m", "n", "o", "p", "q", "r", "s", "t",
    "u", "v", "w", "x", "y", "z"]
        self.already_used=[]
        self.answer_list = []
        self.guess_answer = []
        self.try_at_once = TryAtOnce(self)
        

    
    # 채워야하는 칸 보여주는 함수
    def showing_blanks(self):
        self.answer_list = []

        self.guess_answer = len(self.answer) * [" ___ "]
        print(f"guess_answer : {self.guess_answer}")

        for j in range(len(self.answer)):
            self.answer_list.append(self.answer[j])
        return None

    # 알파벳 입력하고 채워가는 함수
    def really_play_game(self):
        print("사용 가능 알파벳 리스트 : ")
        print("➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖")
        print(self.not_used)
        print("➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖➖")

        
        while True: 
            self.life -= 1 # 기회 하나 깎고
            self.guess = input("알파벳 하나를 입력하세요 : ")

            while True: 
                if self.guess in self.already_used:
                    print("이미 사용한 알파벳입니다!")

                if self.guess in self.answer_list: # answer에 해당 알파벳이 있으면!
                    for i in range(len(self.answer_list)):
                        if self.guess == self.answer[i]:
                            self.guess_answer[i] = self.guess
                            continue
                    # 출력
                    result_print = PrintResult(self)
                    result_print.print_result()

                    # 한번에 여러번 입력하는 함수 d실행
                    success = self.try_at_once.try_at_once()

                    if success:
                        self.guess_answer = list(self.answer)
                    break
                else :
                    # 출력
                    result_print = PrintResult(self)
                    result_print.print_result()
                    break
            if " ___ " not in self.guess_answer:
                          
                print(f"WIN!!정답입니다! 정답은 {self.answer}입니다.")
                print(f"{10-self.life}번의 시도 끝에 성공했습니다 :)")
                nickname = input("닉네임을 입력하세요: ")
                return nickname, self.life
            
            elif self.life == 0:
                print("LOSE!! 모든 기회를 소진했습니다.")
                print(f"정답은 {self.answer}이었습니다.")
                break
        
