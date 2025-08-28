import random
number = int(input('guess a number:\n'))
my_random = random.randint(0,10)
print(my_random)
if my_random == number :
	print('you win')
else :
	print('you lost')