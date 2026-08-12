import json

class Students:
    
    studentslist = []
#defining constructor
    def __init__(self, fname = " ", lname = " ", age = 0, program = " ", rollno = 0):
        self.fname = fname
        self.lname = lname
        self.age = age
        self.program = program
        self.rollno = rollno

#method for adding students
    @classmethod
    def add(cls):
        fname = (input("Enter your first name: ")).capitalize()
        lname = (input("Enter your last name: ")).capitalize()
        while True:
            try:
                age = int(input("Enter your age: "))
                break
            except ValueError:
                print("Not valid input. Only write numerical value.")

        program = (input("Enter your program: ")).upper()
        while True:
            try:
                rollno = int(input("Enter your roll number here: "))
                if any(student.rollno == rollno for student in cls.studentslist):
                    print("Roll number already exists! Enter new roll number.")
                else:
                    break
            except ValueError:
                print("Invalid value!")
        new_submission = cls(fname, lname, age, program, rollno)
        cls.studentslist.append(new_submission)
        print(fname)
        print(lname)
        print(age)
        print(program)
        print(rollno)

#method for searching records of students
    @classmethod
    def search(cls):
        while True:
            try:
                value = int(input("Enter roll number to search for student: "))
                break
            except ValueError:
                print("Enter a valid value!")
        for student in cls.studentslist:
            if student.rollno == value:
                print("Student record found: ")
                print(f"Student Name: {student.fname} {student.lname}")
                print(f"Student Age: {student.age}")
                print(f"Student Program: {student.program}")
                print(f"Student roll number: {student.rollno}")
                print("-" * 20)
                break
        else:
            print("Student not found!")

#method for updating records of students
    @classmethod
    def update(cls):
        while True:
            try:
                value1 = int(input("Enter student roll number here: "))
                break
            except ValueError:
                print("Enter valid value!")

        for student in cls.studentslist:

            if value1 == student.rollno:
                while True:
                    print("Press 1 to update first name.")
                    print("Press 2 to update last name.")
                    print("Press 3 to update age.")
                    print("Press 4 to update program.")
                    print("Press 5 to return to main menu.")
                
                    try:
                        inputval = int(input("Select from choices 1-5: "))
                    except ValueError:
                        print("Enter valid selection!")
                        continue
                    if inputval == 1:
                        student.fname = input("Enter first name: ")
                        cls.save_data()
                        print("Record updated successfully!")
                    elif inputval == 2:
                        student.lname = input("Enter last name: ")
                        cls.save_data()
                        print("Record updated successfully!")
                    elif inputval == 3:
                        while True:
                            try:
                                student.age = int(input("Enter age: "))
                                cls.save_data()
                                print("Record updated successfully!")
                                break
                            except ValueError:
                                print("Please enter valid number!")
                    elif inputval == 4:
                        student.program = input("Enter program: ").upper()
                        cls.save_data()
                        print("Record updated successfully!")
                    elif inputval == 5:
                        break
                    else:
                        print("Enter valid value please!")
            
        print("Student not found!")


#method for deleting records of students
    @classmethod
    def delete(cls):
        while True:
            try:
                value = int(input("Enter roll number to search for student: "))
                break
            except ValueError:
                print("Enter a valid value!")
        for student in cls.studentslist:
            if student.rollno == value:
                cls.studentslist.remove(student)
                print("Student record successfully deleted!")
                break
        else:
            print("Student not found!")

#method for saving data in a json file
    @classmethod
    def save_data(cls):
        data =[]

        for student in cls.studentslist:
            data.append({
                "fname" : student.fname,
                "lname" : student.lname,
                "age" : student.age,
                "program" : student.program,
                "rollno" : student.rollno
            })

        with open("student_data.json", "w") as file:
            json.dump(data, file, indent=4)

#method for loading data from json file
    @classmethod
    def load_data(cls):
        try:
            with open("student_data.json", "r") as file:
                data = json.load(file)

            cls.studentslist = []

            for student in data:
                new_student = cls(
                    student["fname"],
                    student["lname"],
                    student["age"],
                    student["program"],
                    student["rollno"]   
                )
                cls.studentslist.append(new_student)

            print("Data loaded successfully!")

        except FileNotFoundError:
            print("No saved data found. Starting with an empty list.")

        except json.JSONDecodeError:
            print("The JSON file is empty or corrupted.")


        
    def menu(self):
        while True:
            print("\nWelcome to Student Management System!")
            print("Press 1 to add students")
            print("Press 2 to show students")
            print("Press 3 to search students")
            print("Press 4 to update record of student")
            print("Press 5 to delete record of student")
            print("Press 6 to exit")
            while True:
                try:
                    self.number = int(input("Enter your choice: "))
                    break
                except ValueError:
                    print("Please enter a number.")

            if self.number == 1:
                Students.add()
                Students.save_data()

            elif self.number == 2:
                print("Students list: ")
                for student in Students.studentslist:
                    print(f"Student Name: {student.fname} {student.lname}")
                    print(f"Student Age: {student.age}")
                    print(f"Student Program: {student.program}")
                    print(f"Student roll number: {student.rollno}")
                    print("-" * 20)

            elif self.number == 3:
                Students.search()

            elif self.number == 4:
                Students.update()
                Students.save_data()


            elif self.number == 5:
                Students.delete()
                Students.save_data()
                
            
            elif self.number == 6:
                Students.save_data()
                break
            else:
                print("Invalid response. Try again please")


Students.load_data()
s1 = Students()
s1.menu()