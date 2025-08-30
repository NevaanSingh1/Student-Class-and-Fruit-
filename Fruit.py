class fruit:
    taste = "sweet"

    def __init__(self,name,color):
        self.name = name
        self.color = color


apple = fruit("apple", "red")
banana = fruit("banana", "yellow") 
grape = fruit("grape", "purple")
mango = fruit("mango", "yellow") 
apple2= fruit("apple", "green")

print (apple.taste)
print (banana.taste)
print (apple.name, apple.color)
print (banana.name, banana.color)
print (grape.taste)
print (grape.name, grape.color)
print (mango.taste)
print (mango.name, mango.color)
print (apple2.taste)
print (apple2.name, apple2.color)
