class father():
    name="gowtham"

class mother():
    age=30
    name="sowmya"

class child(father,mother):#multiple inheritance 
    
    height=5.6      

child1=child()
print(child1.name)
print(child1.age)