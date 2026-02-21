Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list[]
a=[3,4.5,"python",6+9j,True,False]
print(a)
[3, 4.5, 'python', (6+9j), True, False]
type(a)
<class 'list'>
c=[6]
type(c)
<class 'list'>
#append
a=["python","java","c"]
a.append("c++")
a
['python', 'java', 'c', 'c++']
a.append("ml","ai")
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    a.append("ml","ai")
TypeError: list.append() takes exactly one argument (2 given)
a.append(["ml","ai"])
a
['python', 'java', 'c', 'c++', ['ml', 'ai']]
#extend()
a.extend("html","css")
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.extend("html","css")
TypeError: list.extend() takes exactly one argument (2 given)
a.extend(["html","css"])
a
['python', 'java', 'c', 'c++', ['ml', 'ai'], 'html', 'css']
#insert()
a=["apple","banana","mango"]
a.insert(1,"kiwi")
a
['apple', 'kiwi', 'banana', 'mango']
a.insert("berry",3)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    a.insert("berry",3)
TypeError: 'str' object cannot be interpreted as an integer
a=["black","white","red","pink"]
a.index("white")
1
a.copy()
['black', 'white', 'red', 'pink']
b=a.copy()
b
['black', 'white', 'red', 'pink']
a
['black', 'white', 'red', 'pink']
a=["biryani","icecream","chocolates"]
a,sort()
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    a,sort()
NameError: name 'sort' is not defined. Did you mean: 'sorted'?
a.sort()
a
['biryani', 'chocolates', 'icecream']
b=[8,6,4,0,2,5]
b.sort()
b
[0, 2, 4, 5, 6, 8]
c=[-8,-5,-2,0,-12,-1,-3]
c.sort()
c
[-12, -8, -5, -3, -2, -1, 0]
a=["ml","ai","ds","python"]
a.reverse()
a
['python', 'ds', 'ai', 'ml']
b=[4,5,6,9,10,12]
b.reverse()
b
[12, 10, 9, 6, 5, 4]
>>> #pop
>>> a=["html","css","js"]
>>> a.pop()
'js'
>>> a
['html', 'css']
>>> a.pop("css")
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    a.pop("css")
TypeError: 'str' object cannot be interpreted as an integer
>>> a.pop(1)
'css'
>>> a
['html']
>>> #remove
>>> a=["hi","hello","how"]
>>> a.remove("hi")
>>> a
['hello', 'how']
>>> #len()
>>> a="code"
>>> len(a)
4
>>> b=["code"]
>>> len(b)
1
>>> #count()
>>> a=["sun","moon","star","sky"]
>>> a.count("star")
1
>>> #clear
>>> a=["water","drink"]
>>> a.clear()
>>> a
[]
>>> b=[]
>>> b.append("juice")
>>> b
['juice']
