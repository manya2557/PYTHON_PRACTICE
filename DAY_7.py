marks = int(input("enter your marks:"))
if marks>100:
    print("invalid marks")
elif marks>=95:
    print("grade A")
elif marks>=85:
    print("grade B")
elif marks>=70:
    print("grade C")
elif marks>=50:
    print("grade D")
elif marks>=30:
    print("grade E")
elif marks<30 and marks>0:
    print("fail")
else:
    print("invalid marks")