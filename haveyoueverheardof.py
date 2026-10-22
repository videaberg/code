temp = int(input('Vad är temperaturen? '))
if(temp < 0):
    print('Iskallt!')
elif(temp <= 9):
    print('Kallt!')
elif(temp <= 19):
    print('Ganska svalt.')
else:
    print('Varmt!')