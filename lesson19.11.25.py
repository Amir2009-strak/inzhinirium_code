spisok = []
chisla = input('Введите числа: ')
chisla = chisla.split()
for i in range(len(chisla)):
    chisla[i] = int(chisla[i])

for i in range(len(chisla)):
    if chisla[i] >= 160 and chisla[i] <= 180:
        spisok.append(chisla[i])
        print(len(spisok))
        print(max(spisok)), min(spisok)

