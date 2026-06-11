# ANDRIES DANIEL LOUW | 25302262 | CTIP152 SS3

# GUI COLOURS
YELLOW = "\033[33m"
GREEN = "\033[92m"
RED = "\033[91m"
BLUE = "\033[94m"
BOLD = "\033[1m"
RESET = "\033[0m"

# IMPORTS
from data import students


# MAIN MENU
def mainMenu():

    while True:

        # MENU SCREEN
        print(f"""\n{BOLD}{YELLOW}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
            ★ GRADE ANALYTICS SYSTEM ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
            1 • ADD STUDENT
            
            2 • DISPLAY DISTINCTIONS
            
            3 • DISPLAY TOP PERFORMER
            
            4 • SEARCH BY ID
            
            5 • FILTER PASS/FAIL STATUS
            
            6 • DELETE BY ID
            
            7 • GENERATE CLASS REPORT
            
            8 • CALCULATE STATISTICS
            
            9 • SHUT DOWN SYSTEM
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

        try:
            option = int(
                input(f"{BOLD}{YELLOW}          ➤ ENTER YOUR OPTION: {RESET}{YELLOW}")
            )
        except ValueError:
            print(f"{RED}\n           • INVALID OPTION. Please select between 1 and 9")
            continue

        # ADD STUDENT
        if option == 1:
            addStudent(students)

        # DISPLAY DISTINCTIONS
        elif option == 2:
            displayDistinctions(students)

        # DISPLAY TOP PERFORMER
        elif option == 3:
            displayTopPerformer(students)

        # SEARCH BY ID
        elif option == 4:
            searchByID(students)

        # FILTER PASS/FAIL
        elif option == 5:
            filterByStatus(students)

        # DELETE BY ID
        elif option == 6:
            deleteByID(students)

        # GENERATE CLASS REPORT
        elif option == 7:
            generateReport(students)

        # CALCULATE STATISTICS
        elif option == 8:
            calculateStats(students)

        # SHUT DOWN SYSTEM
        elif option == 9:
            print(f"""\n{BOLD}{RED}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
             SYSTEM SHUTTING DOWN... 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)
            return False

        else:
            print(
                f"{RED}\n             • INVALID OPTION. Please select between 1 and 9"
            )


# VALIDATE STUDENT ID
def validateID(studentID):
    if len(studentID) != 6:
        return False, "Student ID must be 6 characters long"

    if "." not in studentID:
        return False, "Student ID must include a period (.)"

    parts = studentID.split(".")

    if len(parts) != 2:
        return False, "Student ID formate incorrect, example: ST.001"

    letters, numbers = parts

    if len(letters) != 2 or not letters.isalpha():
        return False, "Student ID must include 2 letters before the period (.)"

    if len(numbers) != 3 or not numbers.isdigit():
        return False, "Student ID must include 3 numbers after the period (.)"

    return True, ""


# VALIDATE STUDENT NAME
def validateName(name):
    if not name.isalpha():
        return False, "Name must only contain letters"

    return True, ""


# VALIDATE GRADE
def validateGrade(grade):

    try:
        grade = float(grade)

    except ValueError:
        return False, "Grade should be a number"

    if grade < 0 or grade > 100:
        return False, "Grade should be between 0 and 100"

    return True, ""


# ADD STUDENT
def addStudent(data):

    print(f"""\n{BOLD}{BLUE}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
                  ★ ADD STUDENT ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

    # FIRST NAME
    while True:
        firstName = input(
            f"{BOLD}{BLUE}          ➤ ENTER FIRST NAME: {RESET}{BLUE}"
        ).strip()
        result, message = validateName(firstName)

        if result:
            print(f"{BOLD}{GREEN}          ✔")
            break
        else:
            print(f"{RESET}{RED}          • First name should only contain letters")

    # LAST NAME
    while True:
        lastName = input(
            f"{BOLD}{BLUE}          ➤ ENTER LAST NAME: {RESET}{BLUE}"
        ).strip()
        result, message = validateName(lastName)

        if result:
            print(f"{BOLD}{GREEN}          ✔")
            break
        else:
            print(f"{RESET}{RED}          • Last name should only contain letters")

    # STUDENT ID
    while True:
        studentID = (
            input(f"{BOLD}{BLUE}          ➤ CREATE STUDENT ID: {RESET}{BLUE}")
            .upper()
            .strip()
        )
        result, message = validateID(studentID)

        if result:
            print(f"{BOLD}{GREEN}          ✔")
            break
        else:
            print(f"{RESET}{RED}          • {message}")

    # GRADE 1
    while True:
        grade1 = input(f"{BOLD}{BLUE}          ➤ ENTER GRADE 1: {RESET}{BLUE}").strip()
        result, message = validateGrade(grade1)

        if result:
            print(f"{BOLD}{GREEN}          ✔")
            break
        else:
            print(f"{RESET}{RED}          • {message}")

    # GRADE 2
    while True:
        grade2 = input(f"{BOLD}{BLUE}          ➤ ENTER GRADE 2: {RESET}{BLUE}").strip()
        result, message = validateGrade(grade2)

        if result:
            print(f"{BOLD}{GREEN}          ✔")
            break
        else:
            print(f"{RESET}{RED}          • {message}")

    # GRADE 3
    while True:
        grade3 = input(f"{BOLD}{BLUE}          ➤ ENTER GRADE 3: {RESET}{BLUE}").strip()
        result, message = validateGrade(grade3)

        if result:
            print(f"{BOLD}{GREEN}          ✔")
            break
        else:
            print(f"{RESET}{RED}          • {message}")

    # STORE IN STUDENTS
    if studentID not in data:

        data[studentID] = {
            "firstName": firstName,
            "lastName": lastName,
            "grades": [float(grade1), float(grade2), float(grade3)],
        }

        print(f"""\n{BOLD}{GREEN}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
                ★ STUDENT ADDED ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

    else:
        print(f"""\n{BOLD}{RED}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
               ★ STUDENT NOT ADDED ★ 
             STUDENT ID ALREADY EXISTS 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)


# A1: DISPLAY STUDENTS WITH DISTINCTIONS
def displayDistinctions(data):
    print(f"""\n{BOLD}{BLUE}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          ★ STUDENTS WITH DISTINCTIONS ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

    for studentID, details in data.items():
        average = sum(details["grades"]) / len(details["grades"])

        if average >= 75:
            print(f"""
           {BOLD}{BLUE}STUDENT ID: \t{RESET}{BLUE}{studentID}
           {BOLD}{BLUE}FULL NAME: \t{RESET}{BLUE}{details['firstName']} {details['lastName']}
           {BOLD}{BLUE}AVERAGE: \t{RESET}{BLUE}{average:.2f}%\n\n
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
                  """)


# A2: FIND TOP PERFORMER
def displayTopPerformer(data):

    topPerformerID = ""
    topPerformerFirstName = ""
    topPerformerLastName = ""
    topAverage = 0

    for studentID, details in data.items():

        average = sum(details["grades"]) / len(details["grades"])

        # CHECKS FOR THE HIGHEST GRADE
        if average > topAverage:
            topAverage = average
            topPerformerID = studentID
            topPerformerFirstName = details["firstName"]
            topPerformerLastName = details["lastName"]

    print(f"""\n{BOLD}{GREEN}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
                 ★ TOP PERFORMER ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

    print(f"""
           {BOLD}{GREEN}STUDENT ID: \t{RESET}{GREEN}{topPerformerID}
           {BOLD}{GREEN}FULL NAME: \t{RESET}{GREEN}{topPerformerFirstName} {topPerformerLastName}
           {BOLD}{GREEN}AVERAGE: \t{RESET}{GREEN}{topAverage:.2f}%\n
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
                  """)


# A3: SEARCH BY ID
def searchByID(data):
    print(f"""\n{BOLD}{BLUE}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
            ★ SEARCH BY STUDENT ID ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

    while True:
        searchID = input(
            f"\n{BOLD}{BLUE}          ➤ ENTER STUDENT ID: {RESET}{BLUE}"
        ).upper()

        # VALIDATE ID
        result, message = validateID(searchID)

        if result:
            break
        else:
            print(f"{RED}\n           • {message}")

    # SEARCH FOR STUDET ID IN DATA
    if searchID in data:
        details = data[searchID]

        average = sum(details["grades"]) / len(details["grades"])

        print(f"""\n{BOLD}{BLUE}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
               ★ STUDENT RECORD ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

        print(f"""
           {BOLD}{BLUE}STUDENT ID: \t{RESET}{BLUE}{searchID}\n\n
           {BOLD}{BLUE}FIRST NAME: \t{RESET}{BLUE}{details['firstName']}\n\n
           {BOLD}{BLUE}LAST NAME: \t{RESET}{BLUE}{details['lastName']}
                  """)

        for index, grade in enumerate(details["grades"], start=1):
            print(f"""
           {BOLD}{BLUE}GRADE {index}: \t{RESET}{BLUE}{grade}%
                  """)

        print(f"""
           {BOLD}{BLUE}AVERAGE: \t{RESET}{BLUE}{average:.2f}%\n
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
              """)

    else:
        print(f"""\n{BOLD}{RED}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
             ★ STUDENT ID NOT FOUND ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)


# A4: FILTER BY STATUS
def filterByStatus(data):

    # STUDENTS WHO PASSED
    print(f"""\n{BOLD}{GREEN}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
             ★ STUDENTS WHO PASSED ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

    for studentID, details in data.items():
        average = sum(details["grades"]) / len(details["grades"])

        if average >= 50:
            print(f"""
           {BOLD}{GREEN}STUDENT ID: \t{RESET}{GREEN}{studentID}
           {BOLD}{GREEN}FULL NAME: \t{RESET}{GREEN}{details['firstName']} {details['lastName']}
           {BOLD}{GREEN}AVERAGE: \t{RESET}{GREEN}{average:.2f}%\n
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
                  """)

    # STUDENTS WHO FAILED
    print(f"""\n{BOLD}{RED}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
             ★ STUDENTS WHO FAILED ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

    for studentID, details in data.items():
        average = sum(details["grades"]) / len(details["grades"])

        if average < 50:
            print(f"""
           {BOLD}{RED}STUDENT ID: \t{RESET}{RED}{studentID}
           {BOLD}{RED}FULL NAME: \t{RESET}{RED}{details['firstName']} {details['lastName']}
           {BOLD}{RED}AVERAGE: \t{RESET}{RED}{average:.2f}%\n
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
                  """)


# B1: DELETE BY ID
def deleteByID(data):
    print(f"""\n{BOLD}{BLUE}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
             ★ DELETE BY STUDENT ID ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

    while True:
        deleteID = input(
            f"\n{BOLD}{BLUE}          ➤ ENTER STUDENT ID: {RESET}{BLUE}"
        ).upper()

        # VALIDATE ID
        result, message = validateID(deleteID)

        if result:
            break
        else:
            print(f"{RED}\n           • {message}")
    # CHECKS FOR STUDENT ID IN DATA
    if deleteID in data:

        firstName = data[deleteID]["firstName"]
        lastName = data[deleteID]["lastName"]

        del data[deleteID]

        print(f"""\n{BOLD}{GREEN}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
            ★ STUDENT RECORD DELETED ★ 
                Student ID: {RESET}{GREEN}{deleteID}
                {BOLD}Name: {RESET}{GREEN}{firstName} {lastName}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

    else:
        print(f"""\n{BOLD}{RED}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          ★ STUDENT RECORD NOT DELETED ★ 
               STUDENT ID NOT FOUND
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)


# B2: CLASS REPORT GENERATOR
def generateReport(data):

    print(f"""\n{BOLD}{YELLOW}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
                                            ★ STUDENTS PERFORMANCE REPORT ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

    totalStudents = len(data)

    # CHECKING TO SEE IF THERE ARE ANY STUDENT RECORDS
    if totalStudents == 0:
        print(f"""\n{BOLD}{RED}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
           ★ NO STUDENT RECORDS FOUND ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

    # TABLE HEADER
    print(f"""\n{BOLD}{YELLOW}
        {"STUDENT ID":<15}{"FIRST NAME":<15}{"LAST NAME":<15}{"GRADE 1":<10}{"GRADE 2":<10}{"GRADE 3":<10}{"AVERAGE":<12}{"STATUS":<12} 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)

    for studentID, details in data.items():

        average = sum(details["grades"]) / len(details["grades"])
        
        # RETRIVING ALL 3 GRADES
        grades = details["grades"]
        
        grade1 = grades[0]
        grade2 = grades[1]
        grade3 = grades[2]

        # DETERMINING STUDENT STATUS
        if average >= 75:
            status = "Distinction"
        elif average >= 50:
            status = "Pass"
        else:
            status = "Fail"

        # DISPLAY STUDENT DETAILS
        print("\t"
            f"{RESET}{YELLOW}{studentID:<15}"
            f"{details["firstName"]:<15}"
            f"{details["lastName"]:<15}"
            f"{grade1:<10}"
            f"{grade2:<10}"
            f"{grade3:<10}"
            f"{average:<12.2f}"
            f"{status:<12}\n"
        )
        
    print(f"""\n{BOLD}{YELLOW}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)


# B3: STATISTICS CALCULATION
def calculateStats(data):

    totalSum = 0
    totalStudents = len(data)

    if totalStudents == 0:
        print(f"""\n{BOLD}{RED}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
           ★ NO STUDENT RECORDS FOUND ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)
        return

    for studentID, details in data.items():

        average = sum(details["grades"]) / len(details["grades"])

        totalSum += average

    mean = totalSum / totalStudents

    print(f"""\n{BOLD}{YELLOW}
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
              ★ STUDENT STATISTICS ★ 
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
           {BOLD}{YELLOW}TOTAL CLASS SUM: \t{RESET}{YELLOW}{totalSum:.2f}
           {BOLD}{YELLOW}CLASS MEAN: \t\t{RESET}{YELLOW}{mean:.2f}%
        ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
          """)
