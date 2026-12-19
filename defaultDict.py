from collections import defaultdict 
d=defaultdict(list)
d['a'].append(1)
d['a'].append(2)
d['b'].append(4)

d=defaultdict(set)
d['a'].append(1)
d['a'].append(2)
d['b'].append(4)

d={}
d.setdefault('a',[]).append(1)
d.setdefault('a',[]).append(2)
d.setdefault('b',[]).append(4)

class User:
    def __init__(self,user_id):
        self.user_id=user_id
    def __repr__(self):
        return 'User({})'.format(self.user_id)
        #return f'User({self.user_id})if using ruff 
users=[User(28),User(3),User(99)]
print(users)
'''
and the output is:
[User(23),User(3),User(99)]
'''
print(sorted(users,key=lambda u:u.user_id))
'''
and the output is:
User(3),User(23),User(99)
'''
from operator import itemgetter 
print(sorted(users,key=itemgetter('user_id')))
#and the output is:[User(3),User(23),User(99)]
rows=[
    {'address':'5421 n clark','date':'07/01/2012'},
    {'address':'5148 n clark','date':'07/04/2012'},
    {'address':'5800 e clark','date':'07/02/2012'},
    {'address':'2122 n clark','date':'07/03/2012'},
    {'address':'5645 n ranvenswood','date':'07/02/2012'},
    {'address':'1060 w addition','date':'07/02/2012'},
    {'address':'4801 n broadway','date':'07/01/2012'},
    {'address':'1039 w granville','date':'07/04/2012'},
]
from operator import itemgetter
from itertools import groupby 
print(rows.sort(key=itemgetter('date')))
for date , items in groupby(rows,key=itemgetter('date')):
    print(date)
    for i in items:
        print(' ',i)
from collections import defaultDict 
rows_by_date=defaultDict(list)
for row in rows:
    rows_by_date[row['date']].append(row)
for r in rows_by_date['07/01/2012']:
    print(r)
'''
and the output is:
{'date':'07/01/2012','address':'5412 N clark'}
{'date':'07/01/2012','address':'4801 N Broadway'}
'''
my_list=[1,4,-5,10,-7,2,3,-1]
print([n for n in my_list if n < 0])
#and the output is:[-5,-7,-1]
pos=(n for n in my_list if n >0)
print(pos)
#and the output is:<generator object <genxpr at 0x1006a0eb0>
for x in pos:
    print(x)
"""
and the output is:
1
4 
10 
2 
3 
"""
values=['1','2','-3','-','4','N/A','5']
def is_int(val):
    try:
        x=int(val)
        return True 
    except ValueError:
        return False 
ivals=list(filter(is_int,values))
print(ivals)
#and the output is:['1','2','-3','4',5']
my_list=[1,4,-5,10,-7,2,3,-1]
import math 
print([math.sqrt(n)for n in my_list if n > 0])
#and the output is:
#[1.0,2.0,3.1622776601683795,1.4142135623730951,1.7320508075688772]
clipp_neg=[n if n >0 else 0 for n in my_list]
print(clipp_neg)
#and the output is:
#[1,4,0,10,0,2,3,0]
clip_pos=[n if n < 0 else 0 for n in my_list]
print(clip_pos)
#and the output is:[0,0,-5,-7,0,0,-1]
address=[
    '5412 N clark',
    '5148 N clark',
    '5800 E 58TH',
    '2122 N clark',
    '5645 N ravenswood',
    '1060 W addition',
    '4801 N broadway',
    '1039 W granville',
]
counts=[0,3,10,4,1,7,6,1]
from itertools import compress 
more5=[n > 5 for n in counts]
print(more5)
#and the output is:
#[Flase,False,True,False,Flase,True,True,False]