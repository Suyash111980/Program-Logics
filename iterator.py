# iterator --> fetch one by one 
# sequential --> list tuple string -->iterable 
# iter() --> iterator 
# access --> next(object of iterator )



x=[10,20,30]
x=iter(x)
print(x)
print(next(x))
print(next(x))
print(next(x))
# print (next(x)) error --> stopiteration 

#generator -->one by one value generate 
#yeild -->memory 
#next()


def xyz():
    yield 10
    yield 20


x=xyz()
print(next(x))
op=next(x)
print(op**2)
print(next(x))

