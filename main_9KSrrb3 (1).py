
# son = {}
# for i in range(1 ,6):
#     son[i]=i ** 2
# print(son)
#
#


# s = int(input('son kiriting: '))
# n = {x: x * x  for x in range(1,s + 1) }
# print(n)
#

# dict = {1:1, 2:4, 3:9, 4:16, 5:25}
# value = list(dict.values())
# yigindi = sum(value)
# ortacha = yigindi / len(value)
# print(f"yigindi {yigindi}, ortacha {ortacha}")
#

# key = ['a' , 'b' , 'c']
# value = ['d' ,'g' ,'f' ]
# d = dict(zip(key,value))
# print(d)

# cities = {
#     'Moscow': [550, 370],
#     'London': [510, 510],
#     'Paris': [480, 480],
# }
#
# distance = {}
#
# moscow = cities['Moscow']
# london = cities['London']
# paris = cities['Paris']
#
# moscow_london = ((moscow[0] - london[0]) ** 2 + (moscow[1] - london[1])** 2 ) ** 0.5
# paris_london =  ((paris[0]-london[0]) ** 2 + (paris[1] -london[1]) ** 2 ) ** 0.5
# moscow_paris = ((moscow[0] -paris[0]) ** 2 + (moscow[1] -paris[1]) ** 2 ) ** 0.5
# print(moscow_london, paris_london , moscow_paris)

# goods = {
#     'Lampa': '12345',
#     'Stol': '23456',
#     'Divan': '34567',
#     'Stul': '4567'}
#
# store = {
#     '12345': [
#         {
#             'quantity': 27,
#             'price': 42
#         },
#     ],
#     '23456': [
#         {
#             'quantity': 22,
#             'price': 510
#         },
#         {
#             'quantity': 32,
#             'price': 520
#         },
#     ],
#     '34567': [
#         {
#             'quantity': 2,
#             'price': 1200
#         },
#         {
#             'quantity': 1,
#             'price': 1150
#         },
#     ],
#     '45678': [
#         {
#             'quantity': 50,
#             'price': 100
#         },
#         {
#             'quantity': 12,
#             'price': 95
#         },
#         {
#             'quantity': 43,
#             'price': 97
#         },
#     ],
# }
# for key, value in goods.items():
#     if value in store:
#         print(f"{key}: {store[value]}")
#         overall = 0
#         for i in store[value]:
#             overall += i["quantity"] * i["price"]
#         print(f"{key}: {overall}")

# dict1 = { 'a': 1,   'b': 2 }
# dict2 = {'c' : 3,   'd': 4 }
#
# dict3 = dict1.copy()
# dict3.update(dict2)
# print(dict3)
