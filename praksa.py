"""tapl = ( "apple", "orang", "tmt")
myit = iter(tapl)
print(next(myit))

def fct(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fct(n-1)

print(fct(5))

def fbn(n):
    if n <= 1:
        return n
    else:
        return fbn(n-1) + fbn(n-2)

print(fbn(7))

def lst(nmb):
    if len(nmb) == 0:
        return 0
    else:
        return nmb[0] + lst(nmb[1:])

nbm = [1,2,3,4,5]
print(lst(nbm))

def fnc(n):
    return lambda a: a*n

dpl = fnc(2)
trpl = fnc(3)
print(dpl)
print(trpl)

nmb = [1,2,3,4,5]
nv = list(map(lambda x: x *2, nmb))
print(nv)


def cnt_up(n):
    count = 1
    while count <= n:
        yield count
        count+=1
for i in cnt_up(5):
    print(i)

def fibonacci():
  a, b = 0, 1
  while True:
    yield a
    a, b = b, a + b


gen = fibonacci()
for i in range(100):
  print(next(gen))



try:
    print(x)
except NameError:
    print(".")
except:
    print("!")
finally: #printa bez razlika
    print("3")


class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("Linus", 28)

print(p1.name)
print(p1.age)

class Person:
  def __init__(self, name):
    self.name = name

  def printname(self):
    print(self.name)

p1 = Person("Tobias")
p2 = Person("Linus")

p1.printname()
p2.printname()


with open("example.txt", "w") as file:
    file.write("Hello, this is a file handling example.\n")
    file.write("Python makes file I/O simple.\n")


with open("example.txt", "r") as file:
    content = file.read()
    print(content) # "a" - append; "x" - create

import os
if os.path.exists("demofile.txt"):
  os.remove("demofile.txt")
else:
  print("The file does not exist") # os.rmdir("myfolder") - za folder


  def my_function(*numbers):
      if len(numbers) == 0:
          return None
      max_num = numbers[0]
      for num in numbers:
          if num > max_num:
              max_num = num
      return max_num


  print(my_function(3, 7, 2, 9, 1))



def fun(a: int,b: int) -> int:
    return a

pprint

class A:
    def __init__(self, a: int, b: int):
    self.a = a
    self.b: int

a = A(2,2)


counter = 1
brojac = 0
a = 0
for i in range(1, 1000000):
    n = i
    counter = 0
    while n != 1:
        if n % 2 == 0:
            n = n//2
            counter += 1
        else:
            n = 3*n + 1
            counter += 1
    if counter > brojac:
        a = i
        brojac = counter

print(f'Najdolgata sekvenca e {brojac} ,a brojot odgovoren za toa e {a}')

def startswith(a,b):
    if len(a) < len(b):
        return False
    for i in range(len(b)):
        if a[i] != b[i]:
            return False
    return True


a = str(input("1. "))
b = str(input("2. "))
print(startswith(a,b))"""
#2
"""def contains(a,b):
    if len(a)<len(b):
        return False
    for i in range(len(a) - len(b)+1):
        if a[i:i + len(b)] == b:
            return True
    return False
a = str(input("1."))
b = str(input("2. "))
print(contains(a,b))"""
#3



#4

"""import random
lista = []
counter = 0
while counter < 5:
    num = random.randint(1,25)
    if num not in lista:
        counter+=1
        lista.append(num)
        lista.sort()
print("Eve gi dobitnite brojki ", lista)"""
#5
"""import random
n = int(input("enter a number: "))
count = 0
lista = []
while True:
    person = random.randint(1,n)
    if person not in lista:
        count += 1
        lista.append(person)
        print("Person ",person," heard the rumor!")
    else:
        print("Person", person, "heard the rumor again!")
        break
print(count," people heard the rumor!")"""




#7
""" number =  73167176531330624919225119674426574742355349194934
96983520312774506326239578318016984801869478851843
85861560789112949495459501737958331952853208805511
12540698747158523863050715693290963295227443043557
66896648950445244523161731856403098711121722383113
62229893423380308135336276614282806444486645238749
30358907296290491560440772390713810515859307960866
70172427121883998797908792274921901699720888093776
65727333001053367881220235421809751254540594752243
52584907711670556013604839586446706324415722155397
53697817977846174064955149290862569321978468622482
83972241375657056057490261407972968652414535100474
82166370484403199890008895243450658541227588666881
16427171479924442928230863465674813919123162824586
17866458359124566529476545682848912883142607690042
24219022671055626321111109370544217506941658960408
07198403850962455444362981230987879927244284909188
84580156166097919133875499200524063689912560717606
05886116467109405077541002256983155200055935729725
71636269561882670428252483600823257530420752963450
number = number.replace("\n", "").replace(" ", "")

size = 13
najgolema = 0

for i in range(len(number) - size + 1):
    proizvod = number[i:i+size]
    product = 1
    for n in proizvod:
        product *= int(n)
        if product > najgolema:
            najgolema = product

print(f'Najgolemata sekvenca e {najgolema}'"""


##########################################



"""
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print(f'move')
class Boat:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print(f'sail')

class Plane:
    def __init__(self, brand,model):
        self.brand = brand
        self.model = model
    def move(self):
        print(f'fly')

car1 = Car("Frd", "Mstang")
boat1 = Boat()
plane1 = Plane()

for x in (car1,boat1,plane1):
    x.move() 


class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print(f'move')
class Car(Vehicle):
    pass
class Boat(Vehicle):
    def move(self):
        print(f'sail')
class Plane(Vehicle):
    def move(self):
        print(f'fly')
car1 = Car("Frd", "Mstang")
boat1 = Boat()
plane1 = Plane()
for x in (car1, boat1,plane1):
    print(x.brand)
    print(x.model)
    x.move


# __ pravi privaten property vo klasa; za access getter method treba

class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age
    def get_age(self):
        return self.__age
    def age_set(self,age):
        if age > 0:
            self.__age = age
        else:
            print("Mst be pstive!")


p1 = Person("Mile","150")
print(p1.get_age())

p2 = age_set(26)
print(p2.get.age())
# _ vo klasi se koristi za internal use
"""

"""
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def set_grade(self,grade):
        if 0 <= grade <= 100:
            self.__grade = grade
        else:
            print(f'mst be btween 0 ^ 100 ')
    def get_grade(self):
        return self.__grade

    def pass_no(self):
        if self.__grade >= 80:
            print("Pass")
        else:
            print("fail")

student = Student("Dam", 20)
student.set_grade(86)
print(student.get_grade())
print(student.pass_no())



class Person:
  def __init__(self, name, salary):
    self.name = name
    self._salary = salary # Protected property

p1 = Person("Linus", 50000)
print(p1.name)
print(p1._salary) # Can access, but shouldn't


class Calcualtor:
    def __init__(self):
        self.result = 0
    def __validate(self,num):
        if not isinstance(num,(int,float)):
            return False
        return True

    def add(self, num):
        if self.__validate(num):
            self.result += num
        else:
            print("invalid")


calc = Calcualtor()
calc.add(5)
calc.add(15)
print(calc.result) """


"""class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.engine = self.Engine()
    def drive(self):
        if self.engine.status == "On":
            print(f'Driving the {self.brand} {self.model}')
        else:
            print("Start first")
    class Engine:

        def __init__(self):
            self.status = "Off"
        def start(self):
            self.status = "On"
            print("Running")
        def stop(self):
            self.status = "Off"
            print("Nt running")




car1 = Car("Ford", "Mstang")
car1.drive()
car1.engine.start()
car1.drive()
"""


# __str__ -> human readable; __repr__ -> dev readable
"""
class Student:
    def __init__(self, id):
        self.id = id

    def __eq__(self, other): #comparison
        if not isinstance(other, Student): #isinstance ->
            return NotImplemented
        return self.id == other.id

# __iter__ i __next__ -> iteriranje
class Counter:
    def __init__(self, max):
        self.max = max
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.max:
            raise StopIteration
        self.current += 1
        return self.current

p1 = Counter(12)
for x in p1:
    print(x) """
#zip() - kombinira vo tuples;

"""class LengthValidator:
    def __init__(self, min_val):
        self.min_val = min_val
    def __call__(self, value):
        if len(value) < self.min_val:
            raise ValueError(f'The min chars is {self.min_val}')
        return True

validators = [LengthValidator(8), LengthValidator(5)]
values = ["abcd", "treanr"]
for validator,value in zip(validators, values):
    validator(value) """



def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunction():
    return "Hey sia!"


print(myfunction())

