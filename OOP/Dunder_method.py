class Dog:
    
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_age(self):
        print(f"Age is {self.age} years old.")

    def __str__(self):
        return f"{self.name} is {self.age} years old."

Raja = Dog("Raja", 5)
print(str(Raja))  # Output: Raja is 5 years old.
Raja.show_age()  # Output: Age is 5 years old.
