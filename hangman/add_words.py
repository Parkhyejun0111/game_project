from .config import WORDS

# 추가 단어 생성
class Addwords :
    def __init__(self):
            self.words = WORDS

    def add_words(self):
        xx = input("추가하고 싶은 단어가 있으신가요?(Y/N): ").upper()
        print(f"기본 단어 목록 : {self.words}")

        if xx == "Y":
            while True : 
                print("")
                print("단어들을 띄어쓰기로 구분해 입력하세요.")
                y = input("->  ").lower()
                y = y.split()
                print("")
                print(f"입력받은 리스트 : {y}")
                print("")

                for i in y:
                    if i not in self.words:
                        self.words.append(i)
                    else :
                        print(f"{y[i]}는 이미 있는 어휘입니다.다시 입력해주세요")
                        continue
                print(f"최종 단어 리스트 : {self.words}")
                print("업데이트 된 리스트로 게임을 진행합니다.")
                print("")
                break
        else : 
            print("추가 없이 게임을 진행합니다.")

        return(self.words)