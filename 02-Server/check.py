from main import Server, Match, choose

cases = [
    ((400, 1600), (10, 20), 1100, True, (1100, 1600)),
    ((800, 2400), (10, 20), 1500, True, (1500, 2400)),
    ((100, 1000), (10, 20), 800, True, (800, 1000)),
    ((400, 1600), (8, 10), 970, True, (970, 1600)),
    ((800, 2400), (8, 10), 1370, True, (1370, 2400)),
    ((100, 1000), (8, 10), 670, True, (670, 1000)),
    ((400, 1600), (999, 999), 45555, False, (400, 1600)),
    ((800, 2400), (999, 999), 45955, False, (800, 2400)),
    ((100, 1000), (999, 999), 45255, False, (100, 1000)),
]
selections = [
    ([(400, 1600), (800, 2400), (100, 1000)], (10, 20), 1),
    ([(100, 1000), (800, 2400), (400, 1600)], (10, 20), 1),
    ([], (10, 20), None),
    ([(400, 1600), (400, 1600)], (10, 20), 0),
    ([(400, 1600), (800, 2400), (100, 1000)], (8, 10), 1),
    ([(100, 1000), (800, 2400), (400, 1600)], (8, 10), 1),
    ([], (8, 10), None),
    ([(400, 1600), (400, 1600)], (8, 10), 0),
    ([(400, 1600), (800, 2400), (100, 1000)], (999, 999), None),
    ([(100, 1000), (800, 2400), (400, 1600)], (999, 999), None),
    ([], (999, 999), None),
    ([(400, 1600), (400, 1600)], (999, 999), None),
]

for pair, args, expected, allowed, after in cases:
    item = Server("X", *pair)
    job = Match(*args)
    assert item.measure(job) == expected, ("measure", pair, args, expected)
    assert item.accepts(job) is allowed, ("accepts", pair, args, allowed)
    assert item.state() == pair, "Проверка изменила состояние"
    assert item.apply(job) is allowed, ("apply", pair, args)
    assert item.state() == after, ("state", pair, args, after)

for pairs, args, index in selections:
    items = [Server(str(n), *pair) for n, pair in enumerate(pairs)]
    expected = None if index is None else items[index]
    assert choose(items, Match(*args)) is expected, ("choose", pairs, args, index)
    assert [item.state() for item in items] == pairs, "Выбор изменил данные"

print("Базовые проверки пройдены. Проверьте очередь и свою доработку.")


# Дополнительно проверяем очередь на одних и тех же объектах.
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

expected_steps = [('B', [(400, 1600), (1500, 2400), (100, 1000)]), ('A', [(970, 1600), (1500, 2400), (100, 1000)]), ('—', [(970, 1600), (1500, 2400), (100, 1000)])]
for job, (winner, states) in zip(jobs, expected_steps):
    selected = choose(items, job)
    assert (selected.name if selected is not None else "—") == winner, "Неверный выбор в очереди"
    if selected is not None:
        assert selected.apply(job) is True
    assert [item.state() for item in items] == states, "Ошибка после изменения состояния"

print("Очередь проверена. Запустите собственный пример.")
