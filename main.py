import random
import time

number = 20
#          0  1  2  3   4  5   6  7  8
numbers = [1, 2, 3, 12, 5, 40, 2, 8, 3]
print(numbers)
print(numbers[0])
print(numbers[6])
print(len(numbers)) # masyvo ilgis
numbers[1] = 20
print(numbers)
numbers.append(17)
print(numbers)
numbers.insert(3, 116)
print(numbers)
print(numbers.index(3)) # pagal elementa suranda jo pozicija
print(numbers.reverse())
print(numbers)
# numbers.sort()
numbers.extend([4, 20, 20, 12])
print(numbers)

vardai = ['Žygimantas', 'Gabrielius', 'Jokūbas', 'Vilius']
print(vardai)
print(vardai[1])

arr2d = [
    [1, 4, 10],
    [3, 5, 8],
    [1, 2, 3],
    [5, 10, 5]
]
print(arr2d)
print(arr2d[1])
print(arr2d[1][2])
print(arr2d[3][2])
print(arr2d[-1][-1])


#             0  1  2  3  4  5  6  7  8  9  INDEXAI
my_numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#################### PIRMAS PARAMETRAS INCLUSSIVE, ANTRAS EXCLUSSIVE, JO NEIMA, IMA IKI JO #########################
############################# Multidimensiniuose masyvuose galioja tos pačios taisyklės#############################
#my_numbers[pradžia:galas:žingsnis]
print(my_numbers) #atspaustina viska
print(my_numbers[6]) #atspausdina viena elementa
print(my_numbers[0:4]) #nuo iki
print(my_numbers[4:8])
print(my_numbers[7:]) # nuo 7tos pozicijos iki galo
print(my_numbers[:4]) #nuo pradzios iki nurodytos pozicijos(exclusive, jos neima)
print(my_numbers[-2]) #antra pozicija nuo galo
print(my_numbers[-5:])# 5 paskutiniai irasai
print(my_numbers[:-5])# viskas be 5 paskutiniu irasu
print(my_numbers[2:-5])# nuo antro iki 5tos pozicijos nuo galo
print(my_numbers[-6:-2])# nuo 6to nuo galo iki 2 nuo galo
print(my_numbers[-8:4]) # veikia, neapsikraukit, nepraktiska =D
print(my_numbers[:]) #grazina viska
print(my_numbers[::2]) #visi kas antras
print(my_numbers[::3]) #visi kas trecias
print(my_numbers[1::2]) #nuo pirmo iki galo, kas antras
print(my_numbers[3:7:2]) #nuo 3cio iki 7to kas antras
print(my_numbers[2:-2:2]) #nuo antro iki antro nuo galo kas antras elementas
print(my_numbers[::-1]) #visa imtis atbulai
print(my_numbers[::-2]) #visa imtis atbulai kas antras
print(my_numbers[5::-2]) #nuo 5to elemento kas antas atbulai
print(my_numbers[8:3:-2]) #nuo 8tos pozicijos iki 3cios, kas antras atbulai
print(my_numbers[-2:2:-2]) #nuo antro nuo galo iki antro nuo pradzios kas antras elementas atbulai

imtis = range(0, 10)
print(imtis)
print(imtis[5])

for i in range(0, 10):
    print(i)

for i in range(5):
    print("labas")


vardai = ['Žygimantas', 'Gabrielius', 'Jokūbas', 'Vilius']

for vardas in vardai:
    print(vardas)

numbers = [3, 30, 40, 5, 3]

for num in numbers:
    print(num)
print("---------------")
print(numbers[0])
print(numbers[1])
print(numbers[2])
print(numbers[3])
print(numbers[4])

for i in range(4,12):
    print(i)



for i in range(1000000, 1000010):
    print(i)


#              0             1           2         3
vardai = ['Žygimantas', 'Gabrielius', 'Jokūbas', 'Vilius']

for iteracija, vardas in enumerate(vardai):
    print(f' {iteracija +1 }. {vardas}')

# print(f'mano vardas yra{name}, pavarde {surname}, man yra {age} metu.')

for i, name in enumerate(vardai):
    if i % 2 == 0:
        print(name)

for vardas in vardai:
    vardas = vardas.upper()

print(vardai)

for i, vardas in enumerate(vardai):
    vardai[i] = vardas.upper()
    # vardai[i] = vardai[i].upper()

print(vardai)


for i in range(len(vardai)):
    vardai[i] = vardai[i].upper()

names = [
    "Alexander", "Benjamin", "Charlotte", "Daniel", "Elizabeth",
    "Frederick", "Gabriella", "Henry", "Isabella", "Jacob",
    "Katherine", "Liam", "Madeline", "Nathaniel", "Olivia",
    "Patrick", "Quinn", "Rebecca", "Samuel", "Theresa",
    "Ulysses", "Victoria", "William", "Xavier", "Yvonne",
    "Zachary", "Abigail", "Brandon", "Cassandra", "Derek",
    "Emily", "Francis", "Grace", "Hannah", "Ian",
    "Julia", "Kevin", "Laura", "Michael", "Natalie",
    "Oscar", "Penelope", "Quincy", "Rachel", "Stephen",
    "Tracy", "Uma", "Vincent", "Wendy", "Yosef"
]

for name in names:
    print(name, end= ", ")

print()
print("valio")

# select name from names where length(name) <= 4
for name in names:
    if len(name) <= 4:
        print(name)



numbers = [4, 300, 2, 200, 6, 800, 4, 13]
# numbers.sort()
print(numbers)

# for i, num in enumerate(numbers):
#     if num < numbers[i + 1]:
#         temp = numbers [i + 1]
#         numbers[i + 1] =  numbers[i]
#         numbers[i] = temp


# for i in numbers:
#     for i in range(len(numbers) -1):
#         if numbers[i] < numbers[i + 1]:
#             temp = numbers [i + 1]
#             numbers[i + 1] =  numbers[i]
#             numbers[i] = temp
#
# print(numbers)

for a in range(len(numbers)):
    for b in range(a, len(numbers)):
        # print(f"a={a}|b={b} ",end="")
        print(f'numbers[{a}] < numbers[{b}] | ',end="")
        if numbers[a] < numbers[b]:
            temp = numbers[a]
            numbers[a] =  numbers[b]
            numbers[b] = temp
    print()

# print(numbers)


arr2d = [
    [1, 4, 10],
    [3, 5, 8],
    [1, 2, 3],
    [5, 10, 5]
]

for row in arr2d:
    for num in row:
        print(num,end=" ")
print()

count = 0
sum = 0
for row in arr2d:
    for num in row:
        count += 1
        sum += num

print(count, sum)
print(sum / count)

for i in range(0,10):
    if i % 2 == 0:
        continue
    print(i)
print("--------------------")
for i in range(10):
    if i >= 4:
        break
    print(i)
print("--------------------")
while True:
    dice = random.randint(1,6)
    print(dice)
    if dice == 6:
        break
    print(":)")

print("--------------------")


should_roll_dice = True
while should_roll_dice:
    dice = random.randint(1,6)
    print(dice)
    if dice == 6:
        should_roll_dice = False
    print(":)")

count = 0
times = 10
start_time = time.time()
for i in range(times):
    while True:
        dice = random.randint(1,6)
        count += 1
        # print(dice)
        if dice == 6:
            break
print(f'prireike {count} metimu. tikimybe yra {times / count}')

end_time = time.time()
print(end_time - start_time)



for i in range(100):
    if i % 10 == 0:
        continue
    print(i)

for name in names:
    if len(name) < 9:
        continue
    print(name)
    print(f'vardo ilgis - {len(name)}')



for y in range(1,11):
    for x in range(1, 11):
        print(y * x, end=" ")
    print()

print("-------------------------------")

for y in range(1,11):
    row = ""
    for x in range(1, 11):
        # row += str(x * y) +' '
        row += f'{y * x} '
    print(row)





