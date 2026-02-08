class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
        if not isinstance(name, str):
            raise ValueError("Name must be a string.")
        else:
            self.name = name
        if not isinstance(age, int) or age < 0:
            raise ValueError("Age must be a non-negative integer.")     
        else:
            self.age = age
            print("Person created successfully.")
            return  
p1 = person("Alice", 30)
        
        


 

              