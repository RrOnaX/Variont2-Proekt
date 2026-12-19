class Match:
    def __init__(self, players, spectators, region="EU"):
        self.players = players
        self.spectators = spectators
        self.region = region

class Server:
    def __init__(self, name, used, total, region="EU"):
        self.name = name
        self.used = used
        self.total = total
        self.region = region

    def state(self):
        return self.used, self.total

    def measure(self, job):
        match_ram = 200 + 40 * job.players + 5 * job.spectators
        return self.used + match_ram

    def accepts(self, job):
        limit = self.total * 0.8
        return self.region == job.region and self.measure(job) <= limit

    def apply(self, job):
        if self.accepts(job):
            self.used = self.measure(job)
            return True
        return False

def choose(items, job):
    best = None
    best_free = -1
    for item in items:
        if item.accepts(job):
            free = item.total - item.measure(job)
            if free > best_free:
                best_free = free
                best = item
    return best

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

    for item in items:
        print(item.name, item.state())

if __name__ == "__main__":
    run()
