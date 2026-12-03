d={}

print(type(d))

f={1:"gourav",2:234,13:"gourav"}
print(f)

print(f[13])

f[13]=10000
print(f)
f.update({15:900})
print(f)
f[16]=800
print(f)
del f[1]
print(f)

d={1:100,2:"gourav",3:800}
for i in d:
  print(i,d[i])

print(d.items())
 





