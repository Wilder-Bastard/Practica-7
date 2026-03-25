import random
sps1 = [random.randint(1,100) for x in range (5)]
item=int(input("Введите число, которое вы предполагаете :\n"))
if item in sps1:
    print(f"Случайный набор: {sps1}, ваше число: 14{item} :\n Вы угадали!")
else:
    print(f"Случайный набор: {sps1}, ваше число: {item} :\n Вы не угадали")