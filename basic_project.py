'''Part 3: Mini Project 🏗️
"Student Report Card"
Ask user for name and 3 subject marks
Calculate:
Total marks
Average marks
Grade (A, B, C, Fail) based on average
Print a nice formatted report'''


while True:
    print("\n===== Student Report Card =====")
    
    # Input section
    name = input("Enter Student Name: ")
    sub_mark1 = int(input("Enter marks for Subject 1: "))
    sub_mark2 = int(input("Enter marks for Subject 2: "))
    sub_mark3 = int(input("Enter marks for Subject 3: "))
    
    # Calculations
    total_mark = sub_mark1 + sub_mark2 + sub_mark3
    avg = total_mark / 3
    
    # Grade logic
    if (avg >= 90):
        grade = "A"
        remark = "Excellent 🔥"
    elif (avg >= 65):
        grade = "B"
        remark = "Good 🙂"
    elif (avg >= 45):
        grade = "C"
        remark = "Pass 😐"
    else:
        grade = "Fail"
        remark = "Poor ❌"
    
    # Printing formatted report
    print("\n----- Report Card -----")
    print("Student Name :", name)
    print("Subject 1    :", sub_mark1)
    print("Subject 2    :", sub_mark2)
    print("Subject 3    :", sub_mark3)
    print("Total Marks  :", total_mark)
    print("Average Marks:", avg)
    print("Grade        :", grade)
    print("Remarks      :", remark)
    print("-----------------------\n")
    
    # Ask to continue
    calculate_again = input("Do you want to enter another student? (yes/no): ").lower()
    if calculate_again != "yes":
        print("Okay broo, Byeee")
        break
