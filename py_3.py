day = ["saterday", "sunday", "monday", "tuesday", "wednesday", "thursday", "friday"]
for i in day:
   
    
    if i == "monday":
      continue
    elif i == "thursday":
      break
  
    print(i)
    
for x in range(1, 21 ,2):
     if x == 5:
         continue
     print(x)
     print("End of loops")

t_1 = ["apple", "banana", "cherry"]
 
y_2 = ["apple", "banana", "cherry"]
 
for x in t_1 :
    for y in y_2:
        
        print(x, y)
    
    
    
for i in range(1 , 102 , 2):
    pass
    
def great():
   print("Hello, this is a great function!")

great()   
    
    
def name_specific(name, greeting="Hello"):
    print("Hi,", name , "!", greeting)
    
    
name_specific("John")
name_specific("Jane")


def name_specific(name, greeting):
    print("Hi,", name , ",", greeting)
    
    
name_specific("John","Hello")
name_specific("Jane" , "Hi there!")

def name_specific(*kids):
    print("Hi,   " + kids[2])
name_specific("John", "Jane" , "Doe", "Smith")


def desh_name(country, city , road):
    print("I live in", country, "in the city of " , city , " on the road of " , road)
    
    
desh_name("Bangladesh", "Dhaka" , " 15/4")
desh_name("India" , "Dhilli" , "17/8")
desh_name("Pakistan" , "Karachi" , "12/5")

def fruits_1(Food):
    for x in Food:
        print(x)
        if x == "Banana" or x == "banana" or x == "mango":
            break
        else:
            continue
        
fruits = ["apple" , "banana" , "cherry" , "mango" , "orange"]

fruits_1(fruits)

