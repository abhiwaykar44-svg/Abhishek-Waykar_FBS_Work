correct_userid = 'Abhi'
correct_password = '12345'

userid = input('Enter User ID: ')
password = input('Enter Password:')

if userid == correct_userid and password == correct_password:


    captcha = int('1029')
    print("Your 4 digit number is:", captcha)
    user_cap = int(input('Enter the captcha: '))

    if user_cap == captcha:
        print('login successfully')
    else:
        print('verification failed')

else:
    print('invalid id & password')
