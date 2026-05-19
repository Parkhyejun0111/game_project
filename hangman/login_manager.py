from .config import TRUE_ID
from .config import TRUE_PW
from .config import MAX_LOGIN_ATTEMPTS


# 로그인 함수

class LoginManager:
    def __init__(self):
        self.TRUE_ID = TRUE_ID
        self.TRUE_PW = TRUE_PW
        self.max_attempts = MAX_LOGIN_ATTEMPTS


    def login_try2(self):
        for count in range(self.max_attempts):
                id, pw = input("ID와 PW를 띄어쓰기로 구분해 입력하세요 : ").split()
                if id.isalnum() == False :
                    print("ID는 알파벳과 숫자의 조합입니다. 다시 입력하세요")
                    continue
                elif pw.isdigit() == False :
                    print("PW는 숫자로만 구성됩니다. 다시 입력하세요 ")
                    continue
                elif (id != self.TRUE_ID) | (pw != self.TRUE_PW):
                    print("ID 또는 PW가 틀렸습니다. 다시 입력하세요")
                    continue
                elif (id == self.TRUE_ID) & (pw == self.TRUE_PW):
                    print("로그인에 성공했습니다. 메뉴창으로 이동합니다.")
                    return(id,pw)
 
        print(f"로그인 시도가 {self.max_attempts}회를 초과했습니다. 계정을 잠그고 종료합니다.")
        return None