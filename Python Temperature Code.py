temp = float(input("Enter temperature: "))
unit = input("Enter unit (C/F/K): ").upper() #upper() converts all lowercase inputs into Uppercase letters.


match unit:
  case "C":
    print("Fahrenheit:", (temp * 9/5) + 32)
    print("Kelvin:", temp + 273.15)


  case "F":
    print("Celsius:", (temp - 32) * 5/9)
    print("Kelvin:", (temp - 32) * 5/9 + 273.15)


  case "K":
    print("Celsius:", temp - 273.15)
    print("Fahrenheit:", (temp - 273.15) * 9/5 + 32)


  case _ :
   	   print("Invalid unit")
