from abc import ABC, abstractmethod

class Ntification(ABC):
    @abstractmethod
    def send(self, message):
        pass

class Telegram(Ntification):
    def test(self):
        pass

    def send(self, message):
        print(f"Уведомление чрез ТГ: {message}")

class Email(Ntification):
    def test2(self):
        pass

    def send(self, message):
        print(f"Уведомление чрез e-mail: {message}")
#
# noti1 = Notification()
# noti1.send("Осторожно")
tg_noti1 = Telegram()
tg_noti1.send("привет")
