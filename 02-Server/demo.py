from main import Server, Match, choose

servers = [
    Server("A-EU", 400, 1600, "EU"),
    Server("B-AS", 800, 2400, "AS"),
]

print("Сценарий 1: матч в регионе EU")
match_1 = Match(10, 20, "EU")
selected_1 = choose(servers, match_1)
if selected_1 and selected_1.apply(match_1):
    print("Выбран:", selected_1.name, selected_1.state())
else:
    print("Отложена")

print("Сценарий 2: матч в регионе US")
match_2 = Match(10, 20, "US")
selected_2 = choose(servers, match_2)
if selected_2 and selected_2.apply(match_2):
    print("Выбран:", selected_2.name, selected_2.state())
else:
    print("Отложена")
