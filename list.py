Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #list[]
... a=[3,5.6,"python",9+7j,True,False]
>>> print(a)
[3, 5.6, 'python', (9+7j), True, False]
>>> type(a)
<class 'list'>
>>> b=9
>>> type(b)
<class 'int'>
>>> a=["python","java","c"]
>>> a.append("c++")
>>> a
['python', 'java', 'c', 'c++']
>>> a.append("ai","ml")
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    a.append("ai","ml")
TypeError: list.append() takes exactly one argument (2 given)
>>> a.append(["ai","ml"])
>>> a
['python', 'java', 'c', 'c++', ['ai', 'ml']]
>>> #extend()
>>> a=["java"."html","css"]
SyntaxError: invalid syntax
>>> a=["java","html","css"]
>>> a.extend(["js","bs"])
>>> a
['java', 'html', 'css', 'js', 'bs']
>>> #insert()
>>> b=["apple","banana","grapes"]
>>> b.insert(1,"mango")
>>> b
['apple', 'mango', 'banana', 'grapes']
>>> #sort()
>>> a=["kiwi","mango","apple","dragon","berry"]
>>> a.sort()
>>> a
['apple', 'berry', 'dragon', 'kiwi', 'mango']
b=[9,6,3,0,2,4,20]
b.sort()
b
[0, 2, 3, 4, 6, 9, 20]
#reverse
a=["c","java","html","css"]
a.reverse()
a
['css', 'html', 'java', 'c']
b=[9,10,12,14,15]
b.reverse()
b
[15, 14, 12, 10, 9]
#pop()
a=["black","white","red","blue","pink"]
a.pop()
'pink'
a.pop(2)
'red'
a.pop("white")
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    a.pop("white")
TypeError: 'str' object cannot be interpreted as an integer
a,remove("white")
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    a,remove("white")
NameError: name 'remove' is not defined
a.remove("white")
a
['black', 'blue']
a=["pooja","priya","sweety","cuty"]
a.copy()
['pooja', 'priya', 'sweety', 'cuty']
b=a.copy()
b
['pooja', 'priya', 'sweety', 'cuty']
a.clear()
a
[]
b.append("hi)
         
SyntaxError: unterminated string literal (detected at line 1)
b.append("hi")
         
b
         
['pooja', 'priya', 'sweety', 'cuty', 'hi']
a=["hi","hello","how"]
         
len(a)
         
3
a.count("hello")
         
1
