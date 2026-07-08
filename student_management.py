class Student:
    def __init__(self,name):
        self.name = name
        self.grades = []
    
    def add_grade(self,grade):
        self.grades.append(grade)
    
    def average(self):
        return sum(self.grades) / len(self.grades)
        
    def max_grade(self):
        return  max(self.grades)
    
    def min_grade(self):
        return min(self.grades)
        
    def status(self):
        avg = self.average()
        
        if avg> 17 :
            return "Accept"
        else:
            return "Conditional"
    
    def show_info(self):
        print(f"Name: {self.name} ")
        print(f"Average: {self.average()} ")
        print(f"Max Grade: {self.max_grade()} ")
        print(f"Status: {self.status()} ")
        print(f"Min_grade: {self.min_grade()}")
        

s = Student("Sevda")

s.add_grade(18)
s.add_grade(20)
s.add_grade(17)
s.add_grade(19)

s.show_info()

        