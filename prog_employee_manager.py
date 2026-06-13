class person:
    species="homo sapoens"
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def greet(self):
        return (f"Hi I'm {self.name}, age {self.age}")
    @staticmethod
    def is_adult(age):
        return age>=18
class employee(person):
    company="acme corp"
    bonus_cpt=5
    def __init__(self,name,age,emp_id,salary):
        super().__init__(name,age)
        self.emp_id=emp_id
        self.salary=salary
    def work_intro(self):
        return(f"i work at {employee.company} as id {self.emp_id}")
    def apply_bonus(self):
        self.salary +=self.salary*employee.bonus_cpt/100
    @classmethod
    def set_bonus(cls,new_pct):
        cls.bonus_cpt=new_pct
class manager(employee):
    def __init__(self, name, age, emp_id, salary,team):
        super().__init__(name, age, emp_id, salary)
        self.team=team
    def add_member(self,employee):
        self.team.append(employee)
    def team_intro(self):
        return f"I lead a team of {len(self.team)} peoples."
    def team_total_salary(self):
        s=self.salary
        for i in  self.team:
            s += i.salary
        return s
p = person("Sam", 17)
e1 = employee("Alice", 25, "E001", 100000)
e2 = employee("Bob",   30, "E002", 80000)
m  = manager("Carol", 40, "M001", 150000, [])
m.add_member(e1)
m.add_member(e2)
e1.apply_bonus()
e2.apply_bonus()
m.apply_bonus()                               
print(p.greet())
print(e1.greet())
print(e1.work_intro())
print(e2.greet())
print(e2.work_intro())
print(m.greet())
print(m.work_intro())
print(m.team_intro())
print("alice salary:",e1.salary)
print("bob salary:",e2.salary)
print("carol salary:",m.salary)
employee.set_bonus(10)
m.apply_bonus() 
print(person.is_adult(17))
print(person.is_adult(25))
