p=(4,5)
x,y=p 
print(x)
#and the putput is:4 
print(y)
#and the output is:5 
data=['ACME',50,91.1,(2012,12,21)]
name,shares,price,date=data
print(name)
#and the output is:'ACME'
print(date)
#and the output is:(2012,12,21)
name,shares,price,(year,mon,day)=data 
print(name)
#and the output is:'ACME'
print(year)
#and the output is:2012 
print(mon)
#and the output is:12 
print(day)
#and the output is:21 
p=(4,5)
x,y,z=p 
'''
this will raise an Error:
Traceback (most recent call last):
 File "<stdin>",..., in <module>
 '''
s='HELLO'
a,b,c,d,e=s 
print(a)
#and the output is:'H'
print(b)
#and the output is:'E'
print(e) 
#and the output is:'O'
data=['ACME',50,91.1,(2012,12,21)]
_, shares,price, _ =data 
print(shares)
#and the output is:50 
print(price)
#and the output is:91.1 
