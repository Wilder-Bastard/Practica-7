import random

n=int(input("How much elements do you want?:\n"))
spisok1=[random.randint(1,20) for x in range (n)]

seen=[]
for item in spisok1:
    if item not in seen and spisok1.count(item)>1:
        count=spisok1.count(item)
        print(f"Число {item} повторяется {count} раз")
        seen.append(item)
print (seen)