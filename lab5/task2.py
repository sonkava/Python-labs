import math

def taylor_series(x, n_terms):
    """
    Розкладання f(x) = 1/(1-x) в ряд Тейлора
    f(x) = 1 + x + x^2 + x^3 + ... + x^n
    Збігається при |x| < 1
    """
    if abs(x) >= 1:
        return None, "Ряд не збігається для |x| >= 1"
    
    result = 0
    for i in range(n_terms):
        result += x ** i
    
    return result, None

# Тестування
x = float(input("\nВведіть значення x (|x| < 1): "))
n = int(input("Введіть кількість членів ряду: "))

taylor_result, error = taylor_series(x, n)

if error:
    print(f"\nПомилка: {error}")
else:
    exact_result = 1 / (1 - x)
    print(f"\nРезультат через ряд Тейлора ({n} членів): {taylor_result:.10f}")
    print(f"Точне значення 1/(1-x): {exact_result:.10f}")
    print(f"Похибка: {abs(exact_result - taylor_result):.10f}")
    
    # Формула ряду
    print(f"\nФормула: f(x) = 1 + x + x² + x³ + ... + x^{n-1}")
    print(f"         f({x}) = ", end="")
    terms = [f"{x**i:.4f}" if i > 0 else "1" for i in range(min(5, n))]
    print(" + ".join(terms), end="")
    if n > 5:
        print(" + ...", end="")
    print()
