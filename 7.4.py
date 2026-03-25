import random
g1 = ["Иванов", "Иванков", "Мугивара", "Ророноа", "Маршал Ди", "Корой", "Зенкович", "Утгоф", "Ди Ватерлоо", "Монки Ди"]
g2 = ["Иванов", "Ананьева", "Иванов", "Сверканова", "Коротаева", "Карпова", "Орлова", "Масягина", "Адельшина", "Плотникова"]
random5_from_g1 = random.sample(g1,5)
random5_from_g2 = random.sample(g2,5)
team_sp = random5_from_g2 + random5_from_g1
team = tuple(team_sp)
long = len(team)
print (f"Исходные данные {g1} \n {g2} \n Kоманда - {team}, {long}")
team_U = sorted(team)
print(team_U)
item = "Иванов"
if item in team:
    print ("ТРЕВОГА, ИВАНОВ В КОМАНДЕ")
    count = team.count(item)
    if count > 1:
        print(f"Иванов повторяется {count} раз")