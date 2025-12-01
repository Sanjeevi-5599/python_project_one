# To Store Student Details
stus = {}
#Unique ID's need Set()
stu_ids = set()
#Fixed Courses need Tuple()
courses = ("ECE","MCA","CSE","AI","CSD")
#Methods
def add_stu():
    sid = int(input("Enter Student ID: "))
    if sid in stus:
        print("Student ID already Exists!!")
        return
    #Student Details
    name = input("Enter Student Name: ")
    age = int(input("Enter Student Age: "))
    branch = input(f"Enter Student Branch{courses}: ")
    marks = float(input("Enter Student Marks: "))
    #Each Student Details Must be Stored in a Dictionary
    stu={
        "Name": name,
        "Age": age,
        "Branch": branch,
        "Marks": marks
    }
    stus[sid] = stu
    stu_ids.add(sid)
    print("Student added Successfully...")

def view_stu():
    
    if len(stus)==0:
        print("Student Details are not present")
        return
    
    for k,v in stus.items():
        print(k,v)
        
def search_stu():
    sid = int(input("Enter Student ID to be Searched: "))
    if sid not in stu_ids:
        print("Student Not present!!")
        return
    for x in stu_ids:
        if x == sid:
            print("Student Available")
            print(stus[sid])
    
def del_stu():
    sid = int(input("Enter Student ID to be Delete: "))
    if sid not in stu_ids:
        print("Student Not present!!")
        return
    for x in stu_ids:
        if x == sid:
            stus.pop(sid)
            print("Student Deleted Successfully...")
            
while True:
    print("---Student Record Management System---")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = int(input("Enter the Operation to done(1-5): "))

    if choice == 1:
        add_stu()
    elif choice == 2:
        view_stu()
    elif choice == 3:
        search_stu()
    elif choice == 4:
        del_stu()
    elif choice == 5:
        print("Exiting the Operation...")
        break
    else:
        print("Invalid Operation!!")
