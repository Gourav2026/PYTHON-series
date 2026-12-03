p=open('17_lists.py')

print(p.read())


q=open('25_hello.txt','w')
q.write("i m writing something in paper and ")
q.close()
q=open('25_hello.txt','a')
q.write("i m appending something in this file ")
