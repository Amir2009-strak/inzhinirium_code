'''print('Старт')
c = 10
while c != 0:
    print(c)
    c -= 1
print('Стоп')'''
'''print('Старт')
c = 100
while c != 0:
    print(c)
    c -= 2
print('Стоп')'''
'''print('Старт')
c = 99
while c >= 0:
    print(c)
    c -= 2'''
slovo1 = 'Слово1'
slovo2 = 'Слово2'
while True:
    slovo1 = input('Введите первое слово:')
    slovo2 = input('Введите второе слово:')
    if slovo1[-1] == slovo2[0]:
        print('Правильно')
    else:
        print('Выйти')
        break


