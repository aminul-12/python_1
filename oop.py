class person:
    def __init__(self, name , age):
        self.name = name
        self.age = age
        
name_1 = person("John", 30)
 
    
print(name_1.name  +" " , "hello")
print(name_1.age)

class Person:
  def __init__(mysillyobject, name, age , adress , country , city):
    mysillyobject.adress=adress
    mysillyobject.country = country
    mysillyobject.name = name
    mysillyobject.age = age
    mysillyobject.city = city

  def myfunc(abc):
    print("Hello my name is " + abc.name + " and I am " + str(abc.age) + " years old.")
    
  def myfunc2(efg):
    print("I live in " + efg.city + ", " + efg.country + " on the road of " + efg.adress)
    
p1 = Person("John", 36, "123 Elm St", "USA", "New York")
p1.myfunc()
p1.myfunc2()
