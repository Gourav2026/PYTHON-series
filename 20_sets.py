a={1,2,3,5,5,5,5,6,7}
print(a) # duplicate will not get print

# can't access by index

"""traversal and methods"""

b={2,8,9,0,12}
for i in b:
  print(i)

b.add(1000)
print(b)
b.remove(2)
print(b)
b.clear()
print(b)

"""union of set"""

p={1,2,3,4,5}
q={4,5,6,7,8}
r=p.union(q)
print(r)
t=p.intersection(q)
print(t)