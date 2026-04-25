# 5
class UserLogin:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, input_password):
        if input_password == self.password:
            print("Xush kelibsiz")
        else:
            print("Parol xato")


# Test
user1 = UserLogin("admin", "1234")

user1.login("1234")   
user1.login("1111")
