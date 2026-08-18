amount=int(input('Enter the number of amount='))

five=amount//500
amount=amount%500

two=amount//200
amount=amount%200

one=amount//100
amount=amount%100

fifty=amount//50
amount=amount%50

twenty=amount//20
amount=amount%20

ten=amount//10
amount=amount%10

print(f'five hundred note={five}')
print(f'two hundred note={two}')
print(f'one hundred note={one}')
print(f'fifty note={fifty}')
print(f'twenty note={twenty}')
print(f'ten note={ten}')
print(f'remaning note={amount}')