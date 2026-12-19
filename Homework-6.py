class Streamer:
    def live(self):
        return "Запускаю стрим! Подписывайтесь, ставьте лайки!"

    def earn(self):
        return "Заработал 500 донатов за 2 часа"


class TikToker:
    def live(self):
        return "Снимаю трендовый тикток под песню месяца!"

    def viral(self):
        return "Набрал 3 миллиона просмотров за сутки!"


class Mutant:
    def live(self):
        return "Я... я свечусь в темноте... это мой вайб..."

    def superpower(self):
        return "Летаю и стреляю лазерами из глаз"


# live() от Streamer, потому что он первый в MRO.
# Если поменять на (Mutant, Streamer), сработает live() от Mutant.
class GlowStreamer(Streamer, Mutant):
    def ultimate_content(self):
        return f"Ночной стрим: {self.earn()}, а в финале: {self.superpower()}!"


# live() от Mutant (первый в MRO).
# При (TikToker, Mutant) сработает live() от TikToker.
class ViralCyborg(Mutant, TikToker):
    def ultimate_content(self):
        return f"Киборг в деле: {self.superpower()}. Итог: {self.viral()}"


# live() от TikToker (первый в MRO).
# При (Streamer, TikToker) сработает live() от Streamer.
class DonateMage(TikToker, Streamer):
    def ultimate_content(self):
        return f"Магия контента: {self.viral()} После этого: {self.earn()}"


class ModeratedMixin:
    def live(self):
        return f"Проверено модерацией: {super().live()}"


class ModeratedGlowStreamer(ModeratedMixin, GlowStreamer):
    pass


for cls in (GlowStreamer, ViralCyborg, DonateMage, ModeratedGlowStreamer):
    hero = cls()
    print(f"--- {cls.__name__} ---")
    print(cls.mro())
    print(hero.live())
    print(hero.ultimate_content())