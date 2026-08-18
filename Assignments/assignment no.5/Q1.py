c_id = 'abhi'
c_pass = 1234

attempt = 1

while attempt <= 3 :
    id = str(input('enter a id:'))
    Pass = int(input('enter a pass:'))
    if id == c_id and Pass == c_pass:
        print('succesfully login')
        break
    else:
        print('uncessful login try again')
        attempt = attempt+1
if attempt > 3:
        print('program terminated')

