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
#and the output is:9
from collections import deque 
def search(lines,pattern,history=5):
    previous_lines=deque(maxlen=history)
    for line in lines:
     if pattern in lines:
        yield line,previous_lines
     previous_lines.append(line)
if __name__=='__main__':
   with open('somefile.txt')as f:
      for line,prevlines in sorted(f,'python',5):
         for line in prevlines:
            print(line,end='')
         print(line,end='')
         print('-'*20)
q=deque(maxlen=3)
q.append(1)
q.append(2)
q.append(3)
print(q)
#and th output is:deque([1,2,3],maxlen=3)
q.append(4)
print(q)
#and the output is:deuqe([2,3,4],maxlen=3)
q.append(5)
print(q)
#and the output is:deuqe([3,4,5])
q=deque()
q.append(1)
q.append(2)
q.append(3)
print(q)
#and the output is:deque([1,2,3])
q.appendleft(4)
print(q)
#and the output is:deque([4,1,2,3])
print(q.pop())
#and the output is:3 
print(q)
#and the output is:deque([4,1,2])
print(q.popleft())
#and the output is:4 

import heapq 
nums=[1,8,2,23,7,-4,18,23,42,37,2]
print(heapq.nlargest(3,nums))
#and the output is:[42,37,23]
print(heapq.nsmallest(3,nums))
#and the output is:
portfolio=[
   {'name':'IBM','shares':100,'price':91.1},
   {'name':'AAPL','shares':50,'price':543.22},
   {'name':'FB','shares':200,'price':31.}
]