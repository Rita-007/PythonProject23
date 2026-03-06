b = int(input("Base? "))
p = int(input("Power? "))
answer = b**p
print((f"{b}X" *p+ f"= {answer}").replace("X=", "="))
