class Match:
    def __init__(self, players, spectators):
        self.players = players
        self.spectators = spectators


class Server:
    def __init__(self, name, used, total):
        self.name = name
        self.used = used
        self.total = total

    def state(self):
        return self.used, self.total

    def measure(self, job):
        # TODO 1. Матч требует 200 МБ плюс 40 МБ на игрока и 5 МБ на зрителя. Сколько МБ будет занято всего?
        return 0

    def accepts(self, job):
        # TODO 2. Проверьте условия без изменения объекта.
        return False

    def apply(self, job):
        # TODO 3. Измените состояние только при успехе.
        return False


def choose(items, job):
    # TODO 4. Верните один из объектов items либо None.
    return None


def run():
    items = [
        Server("A", 400, 1600),
        Server("B", 800, 2400),
        Server("C", 100, 1000),
    ]
    jobs = [
        Match(10, 20),
        Match(8, 10),
        Match(999, 999),
    ]

    for job in jobs:
        print("Заявка", job.players, job.spectators)
        selected = choose(items, job)
        if selected is None:
            print("Отложена")
        else:
            before = selected.state()
            if selected.apply(job):
                print(selected.name, before, "→", selected.state())
            else:
                print("Ошибка выбора")

    # TODO 5. Выведите имена и итоговые состояния всех объектов.


if __name__ == "__main__":
    run()
