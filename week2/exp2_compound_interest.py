print("hello saiii(25331A05O2)")
print("compound interest calculation\n")
p=float(input("enter the principle amount: "))
t=float(input("enter the allocated duration for repayment: "))
r=float(input("enter the rate of interest: "))
CI=(p*(1+r/100)**t)-p
print(f"the compound interest is: {CI}")
