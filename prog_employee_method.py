class employee:
    company="acme corp"
    raise_pct=5
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def apply_raise(self):
            self.salary += employee.raise_pct
    @classmethod
    def set_raise_percentage(cls,new_pct):
        cls.raise_pct=new_pct
    @classmethod
    def from_string(cls,csv_line):
        name, salary = csv_line.split(",")
        return cls(name, float(salary))
    @staticmethod
    def is_valid_salary(amount):
         if amount is int and amount>0:
              return True
         else:
              return False
e1 = employee("Alice", 100000)
e2 = employee("Bob",   80000)
e3 = employee.from_string("Carol,75000")
e1.apply_raise()               
employee.set_raise_percentage(10)
e2.apply_raise()                  
e3.apply_raise() 
print(f"{e1.name} -> {e1.salary}")
print(f"{e2.name} -> {e2.salary}")
print(f"{e3.name} -> {e3.salary}")

