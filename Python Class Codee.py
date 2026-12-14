class Employee:

    def __init__ (self,Name,Department,Salary):
        self.Name=Name
        self.Department=Department
        self.Salary=Salary
    

    def display(self):
        print("Name",self.Name)
        print("Department",self.Department)
        print("Salary",self.Salary)


emp1=Employee("KARAN","DATA SCIENCE",800000)
emp2=Employee("Alok","Computer Science",540000)

emp1.display()
emp2.display()


User={"KARAN":123456,"AJAY":78910,"ANSHIKA":23456}
User_Name=input("Enter a User Name :")
Password=input("Enter a Password:")
for attempt in range(3):
    if User_Name in User[User_Name]== Password:
        print("Login Successful!!")
        break

    else:
         print("Invalid credentials")
         print("Attempts remaining:",2-attempt)
else:
    print("Account access blocked")
