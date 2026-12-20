#Type Conversion and Type Casting 
age = input("Enter your age:")
print(age, type(age))
new_age = int(age)+1
print(new_age,type(new_age))
print(float(new_age))
print(1+2.5) #implicit
print(1 + int(2.999)) #explicit

#sum program => a, b => sum
a = int(input("Enter a: ")) 
b = int(input("Enter b: "))
sum = a + b
print(sum)

name = "Aasana Rai"
grade = 'A'

#string operation
print(name.upper())
print(name.lower())
print(name.find("sana")) #index => position
