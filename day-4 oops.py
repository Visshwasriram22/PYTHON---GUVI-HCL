class student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def get_details(self):
        print("The student name is ",self.name,"marks",self.marks)
    
s1=student("Saravana",23,70)
s2=student("Ganesh",25,80)
s1.get_marks()
s2.get_marks()


