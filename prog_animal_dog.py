class animal:
    def __init__(self,name,sound):
        self.name=name
        self.sound=sound
    def speak(self):
        return (f"{self.name} says {self.sound}")
    def __str__(self):
        return self.speak()
class dog(animal):
    def __init__(self,name,breed):
        super().__init__(name,"woof")
        self.breed=breed
    def describe(self):
        return (f"{self.name} is a {self.breed}")
    def __str__(self):
        return f"{self.speak()} and is a {self.breed}"
a=animal("cat","meow")
d1=dog("buddy","labrador")
d2=dog("rex","beagle")
print(a)
print(d1)
print(d2)
