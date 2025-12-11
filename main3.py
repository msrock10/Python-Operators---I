print("Enter Marks Obtained in 4 Subjects: ")
math = int(input("maths:"))
english = int(input("english :"))
science = int(input("science :"))
urdu = int(input("urdu :"))

sum = math + english + science + urdu
print("The total sum of all 4 subjects is:", sum)
perc=(sum/400)*100
print(end="percentage mark =")
print(perc)