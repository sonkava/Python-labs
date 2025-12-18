import math

x = float(input("Введіть значення x: "))

numerator = math.exp(-3 * x) + math.tan(4 * x - 1)

cos_2x = math.cos(2 * x)
denominator = abs(math.cos(x)) + math.sqrt(cos_2x)
    
if denominator == 0:
    print("\nПомилка: знаменник дорівнює нулю!")
else:

    y = numerator / denominator
        
    print(f"\nРезультат обчислення:")
    print(f"y = {y}")
    print(f"y = {y:.6f}") 

