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
        