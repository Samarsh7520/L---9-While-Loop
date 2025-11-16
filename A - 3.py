n1 = int(input("Enter first Number:"))
n2 = int(input("Enter Second Number: "))

while n2!=0:
    t=n2
    n2=n1%n2
    n1=t

hcf=n1
print("HCF is: ", hcf)