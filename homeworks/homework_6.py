class Streamer:
    def live(self):
        return "Запускаю стрим! Подписывайтесь, ставьте лайки!"

    def earn(self):
        return "заработал 500 донатов за 2 часа"


class TikToker:
    def live(self):
        return "Снимаю трендовый тикток под песню месяца!"

    def viral(self):
        return "набрал 3 миллиона просмотров за сутки!"


class Mutant:
    def live(self):
        return "Я... я свечусь в темноте... это мой вайб..."

    def superpower(self):
        return "летаю и стреляю лазерами из глаз"

# в конце персонажа слово Streamer, значит он в первую очередь стример
# выдаст класс Streamer, тк в списен MRO он идет впереди
# сработает метод класса Mutant, выдаст текст live() из класса Mutant
class GlowStreamer(Streamer, Mutant):
    def ultimate_content(self):
        return f"Сегодня {self.earn()}, благодаря этому я {self.superpower()}"

# не все киборги мутанты, но уж точно они ближе к мутанту, чем к тиктокеру
# выдаст класс Mutant, тк в списен MRO он идет впереди
# сработает метод класса TikToker, выдаст текст live() из класса TikToker
class ViralCyborg(Mutant, TikToker):
    def ultimate_content(self):
        return f"Снял на видео, как я {self.superpower()}. Благодаря этому {self.viral()} в ТикТоке"

# донатят в основном на стримах, чем в тикитоке
# выдаст класс Streamer, тк в списен MRO он идет впереди
# сработает метод класса TikToker, выдаст текст live() из класса TikToker
class DonateMage(Streamer, TikToker):
    def ultimate_content(self):
        return f"Я такой крутой, сегодня {self.earn()} на стриме, а до этого в ТикТоке {self.viral()}"

first = GlowStreamer()
second = ViralCyborg()
third = DonateMage()
print(GlowStreamer.mro())
print(first.live())
print(first.ultimate_content())

print(ViralCyborg.mro())
print(second.live())
print(second.ultimate_content())

print(DonateMage.mro())
print(third.live())
print(third.ultimate_content())

