name = "Pradeep"
attendance = 85
marks = 75
fees_paid = True
assignment_submitted = True


if attendance >= 75:
    if marks <= 90:
      print(name,"Grade A+")
    elif marks >=  75 and marks < 90:
       if fees_paid  and assignment_submitted:
          print(name,"Eligible for Grade A")
    else:
       print(name, "Complete pending requirements")
else:
    print(name,"Grade B")

if not attendance >= 75:
        print(name, "Not eligible due to low attendance")

if marks >= 75 or attendance >= 90:  
    print("Student qualifies for academic recognition")

          
