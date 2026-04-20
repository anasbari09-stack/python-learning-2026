# tee ratkaisusi tänne
class Course:
    def __init__(self, name:str):
        self._name = name
        self._grade = 0
        self._credits = 0
    def name(self):
        return self._name 
    
    def grade(self):
        return self._grade
    
    def credits(self):
        return self._credits
    
    def add_course(self, grade:int, credits:int):
        if grade > self._grade:
            self._grade = grade
        
        self._credits = credits
    def __str__(self):
        return f"{self._name} ({self._credits} cr) grade {self._grade}"


class CourseRecords:
    def __init__(self):
        self._courses = {}

    def add_courses(self, name:str, grade:int, credits:int):
        if not name in self._courses:
            self._courses[name] = Course(name)

        self._courses[name].add_course(grade, credits)
        
    def get_course(self, name:str):
        if not name in self._courses:
            return None
        return self._courses[name]
    
    def all_entries(self):
        return self._courses






class CourseRecordsInterface:
    def __init__(self):
        self._courses = CourseRecords()
    
    def help(self):
        print("1 add course")
        print("2 get course data")
        print("3 statistics")
        print("0 exit")
    
    def add_course(self):
        course_name = input("course: ")
        course_grade = int(input("grade: "))
        course_credits = int(input("credits: "))
        self._courses.add_courses(course_name, course_grade, course_credits)
    
    def search_course(self):
        course_name = input("course: ")
        course = self._courses.get_course(course_name)
        if course == None:
            print("no entry for this course")
            return
        print(course)

    def statics(self):
        all_courses = self._courses.all_entries()
        completed_courses = len(all_courses)
        credits = 0
        mean = 0
        grade_distribution = {5:0, 4:0, 3:0, 2:0, 1:0}
        for course in all_courses.values():
            credits += course.credits()
            mean += course.grade()
            grade_distribution[course.grade()] += 1
        mean = mean / completed_courses
        print(f"{completed_courses} completed courses, a total of {credits} credits")
        print(f"mean {mean:.1f}")
        print("grade distribution")
        print(f"5: {grade_distribution[5] * "x"}")
        print(f"4: {grade_distribution[4] * "x"}")
        print(f"3: {grade_distribution[3] * "x"}")
        print(f"2: {grade_distribution[2] * "x"}")
        print(f"1: {grade_distribution[1] * "x"}")

    def execute(self):
        self.help()
        while True:
            command = input("command: ")
            if command == "0":
                break
            elif command == "1":
                self.add_course()
            elif command == "2":
                self.search_course()
            elif command == "3":
                self.statics()
            else:
                self.help()

CourseRecordsInterface().execute()

    


        
    
