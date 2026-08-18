A=int(input('Enter the side A of triangle.'))
B=int(input('Enter the side B of triangle.'))
C=int(input('Enter the side C of triangle.'))

if(A+B>C)and (B+C>A) and (C+A>B):
    print(f'Triangle is valid:')
else:
    print(f'Triangle is not valid:')