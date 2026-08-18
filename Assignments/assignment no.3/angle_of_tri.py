A=int(input('Enter the angle A of triangle.'))
B=int(input('Enter the angle B of triangle.'))
C=int(input('Enter the angle C of triangle.'))
D=A+B+C
if(D == 180):
    print(f'Triangle is valid:')
else:
    print(f'Triangle is not valid:')