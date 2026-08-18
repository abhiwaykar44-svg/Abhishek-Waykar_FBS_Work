days = int(input('Enter the days.'))
years = days//365
days = days%365
weeks = days//7
days = days%7

print(f'years:{years},{weeks},{days}')