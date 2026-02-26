from abc import ABC, abstractmethod
class Course(ABC):
    def __init__(self, course_name, duration):
        self.course_name = course_name
        self.duration = duration
    @abstractmethod
    def course_details(self):
        pass
class ProgrammingCourse(Course):
    def course_details(self):
        print("Course:", self.course_name)
        print("Duration:", self.duration)
        print("Category: Programming\n")
class DesignCourse(Course):
    def course_details(self):
        print("Course:", self.course_name)
        print("Duration:", self.duration)
        print("Category: Design\n")
class MarketingCourse(Course):
    def course_details(self):
        print("Course:", self.course_name)
        print("Duration:", self.duration)
        print("Category: Marketing\n")
c1 = ProgrammingCourse("Python Basics", "3 Months")
c2 = DesignCourse("Graphic Design", "2 Months")
c3 = MarketingCourse("Digital Marketing", "4 Months")

c1.course_details()
c2.course_details()
c3.course_details()