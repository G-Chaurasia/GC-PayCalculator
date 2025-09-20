# GC-PayCalculator
# A simple program to calculate pay with overtime

sh = input("Enter Hours: ")
sr = input("Enter Rate: ")

# convert inputs to floats
fh = float(sh)
fr = float(sr)

# check for overtime
if fh > 40:
    print("Overtime")
    reg = fr * fh
    otp = (fh - 40.0) * (fr * 0.5)
    xp = reg + otp
else:
    print("Regular")
    xp = fh * fr

print("Pay:", xp)
