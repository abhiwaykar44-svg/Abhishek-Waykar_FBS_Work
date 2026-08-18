num=int(input('Enter the number.'))

hundreds =num//100
tens =(num//10)%10
ones =num %10

sum=hundreds+tens+ones

print(f'sum of digit:{sum}')

 