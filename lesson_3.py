class BankAccount:
    def __init__(self, name, balance, secret_code):
        self._name = name
        self.__balance = balance
        self.__secret_code = None
        self.__secret_code = secret_code

    # геттер
    def get_balance(self):
        return self.__balance

    def get_secret_code(self):
        return self.__secret_code

    # сеттер
    def set_secret_code(self, new_secret_code):
        if len(new_secret_code) < 6:
            # print("Новый код сликшком короткий")
            raise ValueError("-")
        self.__secret_code = new_secret_code

    @property
    def secret_code(self):
        return self.__secret_code

    @secret_code.setter
    def secret_code(self, new_secret_code):
        print(f"внутри сеттера {self.__secret_code}")
        if len(new_secret_code) < 6:
            # print("Новый код сликшком короткий")
            raise ValueError("-")
        self.__secret_code = new_secret_code

lala_account = BankAccount("Lala", 10000, "abcdef")
print(lala_account._name)
# lala_account.__balance = 1000
lala_account._name = 'Lulu'
print(lala_account.__dict__)
# print(lala_account._name, lala_account.__balance)
print(lala_account.get_balance())
print(lala_account.get_secret_code())
lala_account.set_secret_code("qwerty")
print(lala_account.get_secret_code())
print(lala_account.secret_code)
lala_account.secret_code = "qwerty123"
print(lala_account.secret_code)

