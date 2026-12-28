import math as m 

print(m.sqrt(25))
print(m.ceil(4.4))
print(m.floor(4.9))
print(m.factorial(4))
print(m.pow(2,5))
print(m.pi)
print(round(78.8))

import random as r

print(r.random()) #0-1 range 
print(r.randint(1,5))
print(r.randrange(1,5,2))

x=['red','black','pink','blue']
print(r.choice(x))
print(r.choices(x,k=2))
print(r.sample(x,k=2))


y=[10,20,30,40,50]
print(y)
r.shuffle(y)
print(y)

import datetime as d 
today=d.datetime.now()

print(today)

print(today.date)
print(today.year)
print(today.month)
print(today.year)

print(today.strftime("%d-%b-%y"))
print(today.strftime("%H:%M:%S"))

