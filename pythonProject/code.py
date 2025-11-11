true_password = 'Vlad777'
user = input('Entré le code: ')
while user != true_password:
    print('le code est invalidé')
    user = input('Entré le code: ')
else:
    print('Entré accépté')
