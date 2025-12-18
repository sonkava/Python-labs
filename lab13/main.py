import numpy as np
import matplotlib.pyplot as plt

# Параметри функції
def y_function(x):
    """Функція Y(x) = cos(x²) / x"""
    return np.cos(x**2) / x

# Створення масиву значень x
# Починаємо з малого значення замість 0, щоб уникнути ділення на нуль
x = np.linspace(0.1, 5, 1000)

# Обчислення значень y
y = y_function(x)

# Створення графіка
plt.figure(figsize=(10, 6))
plt.plot(x, y, 'b-', linewidth=2, label=r'$Y(x) = \frac{\cos(x^2)}{x}$')

# Налаштування графіка
plt.title('Графік функції Y(x) = cos(x²)/x', fontsize=16, fontweight='bold')
plt.xlabel('x', fontsize=14)
plt.ylabel('Y(x)', fontsize=14)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(fontsize=12)
plt.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
plt.axvline(x=0, color='k', linestyle='-', linewidth=0.5)

# Додавання додаткової інформації
plt.text(0.5, plt.ylim()[1]*0.9, 'Варіант 16', 
         fontsize=10, bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

# Налаштування відображення
plt.xlim(0, 5)
plt.tight_layout()

# Збереження графіка у PNG файл
plt.savefig('variant_16_graph.png', dpi=300, bbox_inches='tight')
print("Графік успішно збережено у файл 'variant_16_graph.png'")

# Відображення графіка
plt.show()

# Додаткова інформація про функцію
print(f"\nІнформація про функцію:")
print(f"Функція: Y(x) = cos(x²) / x")
print(f"Діапазон x: [0.1, 5]")
print(f"Мінімальне значення Y: {np.min(y):.4f}")
print(f"Максимальне значення Y: {np.max(y):.4f}")
print(f"Значення Y при x=1: {y_function(1):.4f}")
print(f"Значення Y при x=5: {y_function(5):.4f}")
