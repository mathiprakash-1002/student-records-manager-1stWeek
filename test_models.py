from models import Student, Course
s = Student(1, "Asha", 20)
c = Course(1, "Python")
s.enroll(c.name)
c.add_student(s.record_id)
print(s.to_dict())
print(c.to_dict())

from models import Student, Course
from storage import save_data, load_data
 
students = [Student(1, "Asha", 20)]
courses = [Course(1, "Python")]
 
students[0].enroll("Python")
courses[0].add_student(1)
 
save_data(students, courses)
 
loaded_students, loaded_courses = load_data()
print(loaded_students[0].name)
print(loaded_courses[0].name)