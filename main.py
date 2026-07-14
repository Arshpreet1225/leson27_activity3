class parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
p1=parrot("lisa",5)
p2=parrot("blu",3)
print("p1 is a ",p1.species)
print(p1.name,"is ",p1.age,"years old")
print("p2 is a",p2.species)
print(p2.name,"is ",p2.age,"years old")