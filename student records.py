# Student records

subject_hss = ["ENGLISH", "MATHEMATICS", "PHYSICS", "CHEMISTRY", "COMPUTER SCIENCE"]
subject_sss = ["ENGLISH", "LANGUEGE", "MATHEMATICS", "SCIENCE", "SOCIAL STUDIES"]
mark = 100
pass_fail = []

def subject(student_class):
    if 11 <= student_class <= 12:
        return details(subject_hss)
    elif student_class<=10:
        return details(subject_sss)
    else:
        print("Enter a valid option.")

def details(n):
    
    total_mark = 0
    
    for i in n:
        sub = eval(input(f"Enter the mark for {i} out of 100: "))
        p = percentage_ind(sub)
        print(f"The percentage of {i}: {p}")
        k = pass_fail_ind(sub)
        pass_fail.append(k)
        print(f"You have {k} in {i}")
        total_mark += sub
    return total_mark
      
def pass_fail_ind(sub):
    if sub <= 34:
        k = "FAILED"
    elif 35 <= sub <= 100:
        k = "PASSED"
    else:
        k = "Enter the valid mark"
    return k
        
def percentage_ind(sub):
    p = (sub/mark)*100
    return p

def total_percentage():
     p = (total_mark/mark)*500
     return p

number = eval(input("Enter the number of students: "))
for i in range(1, number+1):
    print("______________________________________________")
    student= str(input("Enter the name of the student: "))
    roll = int(input(f"Enter the roll number of {student}: "))
    student_class = eval(input("Enter the class: "))
    section = str.upper(input("Enter the section: "))

    m = subject(student_class)
    total_percentage = (m/500)*100
    print("Total Mark: ", m, "/500")
    print("Total Percentage: ", total_percentage, "/500")
    if "FAILED" in pass_fail:
        print("You have failed the class.")
    else:
        print("You have passed the class.")
