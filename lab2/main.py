import math

x = 1.2
delta_x = 0.4

print("x\t\ty")
print("-" * 30)

while x <= 3.8:
    if x**2 - 1 != 0:
        y = (5 * math.log10(x)) / (x**2 - 1)
        print(f"{x:.1f}\t\t{y:.6f}")
    else:
        print(f"{x:.1f}\t\tНе визначено")
    
    x += delta_x
