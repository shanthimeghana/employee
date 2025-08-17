class employee:
    def __init__(self,role,department,salary):
        self.role=role
        self.department=department
        self.salary=salary
    def showDetails(self):
        print("role: ",self.role)
        print("department: ",self.department)
        print("salary: ",self.salary)
        
class engineer(employee):
    def __init__(self,name,age):
        self.name=name
        self.age=age
        super().__init__("engineer","IT","900000")
        
e1=engineer("anuragh",22)
e1.showDetails()