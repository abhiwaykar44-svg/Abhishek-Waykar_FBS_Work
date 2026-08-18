num=int(input('Enter the number.'))

one =num%10
ten =(num//10)%10
hundred =num //100

rev=(one*100+ten*10)+hundred

print(f'sum of digit:{rev}')

 