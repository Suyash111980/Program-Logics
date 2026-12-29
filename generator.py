# #generator -->one by one value generate 
# #yeild -->memory 
# #next()


# def xyz():
#     yield 10
#     yield 20


# x=xyz()
# print(next(x))
# op=next(x)
# print(op**2)
# print(next(x))



def data():
    yield 'rahul'
    yield 'ram'
    yield 'gita'

x=iter(data())

print("hello my name is ",next(x))
print("how are u  ",next(x))
print("bye  ",next(x))

