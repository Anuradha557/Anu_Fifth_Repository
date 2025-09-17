class Five_student_average:
    def __init__(self, sub1, sub2,sub3, sub4, sub5):
        self.sub1 = sub1
        self.sub2 = sub2
        self.sub3 = sub3
        self.sub4 = sub4
        self.sub5 = sub5

    def average(self):
        avg = (self.sub1 + self.sub2 + self.sub3 + self.sub4 + self.sub5) / 5
        print("Average of 5 sub is:", avg)
obj1 = Five_student_average(10,20,30,40,50)
obj2 = Five_student_average(20,30,40,50,60)
obj1.average()
obj2.average()


