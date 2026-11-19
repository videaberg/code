s = input('skriv en text: ')
s2 = s[::-1]
i = 0
for c in s2:
    if c == ' ' or c == '\t':
        break
    i = i + 1
if i < len(s):
    print(f'Sista vita tecken finns på plats nr {len(s2)-1-i} ')
else:
    print('Inget vitt tecken. ')