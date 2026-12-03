class Loginpage:
    def __init__(self):
        self.username="Standard_User"
        self.password="Secret_Sauce"
        self.login_button="login_button"

    def enter_username(self):
        print("Entering Username", self.username)
    def enter_password(self):
        print("Entering Password", self.password)
    def click_login(self):
        print("Clicking Login Button", self.login_button)

