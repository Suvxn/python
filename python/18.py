#strings
c='hello'
a = "hello"
p ="it's raining"
q= """we can write multiline strings"""


#indexing
print(c[0])

#types of indexing
#positive indexing
#negative indexing

print(a[-1])
print(a[-3])


#slicing
char = "Hello world"
print(char[0:5])
print(char[2:])
print(char[:4])
print(char[:])
print(char[0:13:2])
print(char[::-1])

#edit&delete
#strings are immutable
c = "hello"
print(c)


#operations on strings
c = "hello" + "world"
print(c)
print("hello"*4)
print("x"*50)
print("h"in c)

c = "kolkata"
print(len(c))
print(max(c))
print(min(c))
print(sorted(c))
print(sorted(c, reverse=True))

#capitalize/title/ upper/lower/swapcase

x = "it is raining today"
print(x.capitalize())
print(x.title())
print(x.upper())
print(x.lower())
print(x.count("i"))

y = "hIjRu BOiz"
print(y.swapcase())

chac="it is raining cats and dogs"

print(chac.find("r"))
print(chac.index("raining"))
print(chac.endswith("cats"))
print(chac.startswith("it"))

d = "hello my name is {} and I am {}"
print(d.format("Suvan",20))

print("flat20".isalnum())
print("flat20".isalpha())
print("20".isdigit())
print("hello world".isidentifier())
print("hello_world".isidentifier())


#split
print("who is the prime minister of India ?".split())
print("who is the prime minister of India ?".split("is"))

#join
print(" ".join(['who', 'is', 'the', 'prime', 'minister', 'of', 'India', '?']))

#replace
print("hi my name is Suvan".replace("Suvan","Riri"))

#strip
name = "           Suvan        "
print(name.strip())