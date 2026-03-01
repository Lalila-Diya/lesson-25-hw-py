class Dog:
    species = "Chao Chao"
def _init_(self, name, breed): 
    self.name = name
    self.breed = breed
def display(self) :
    print("Name: ", self.name)
    print("Breed: ", self.breed)
    print("Species: ", Dog.species)

dog1 = Dog("Tom", "American Chao Chao")
dog2 = Dog("Max", "English Chao Chao")
print("Details of Dog 1:") 
dog1.display()
print("\nDetails of Dog 2:")
dog2.display()