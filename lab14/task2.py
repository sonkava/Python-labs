import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
import matplotlib.patches as mpatches

# Параметри функції
def y_function(x):
    """Функція Y(x) = cos(x²) / x"""
    return np.cos(x**2) / x

# Створення фігури та осей
fig, ax = plt.subplots(figsize=(10, 6))

# Повний діапазон x
x_full = np.linspace(0.1, 5, 1000)
y_full = y_function(x_full)

# Налаштування осей
ax.set_xlim(0, 5.2)
ax.set_ylim(np.min(y_full) - 0.2, np.max(y_full) + 0.2)
ax.set_xlabel('x', fontsize=14)
ax.set_ylabel('Y(x)', fontsize=14)
ax.set_title('Анімація графіка функції Y(x) = cos(x²)/x', 
             fontsize=16, fontweight='bold')
ax.grid(True, linestyle='--', alpha=0.7)
ax.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
ax.axvline(x=0, color='k', linestyle='-', linewidth=0.5)

# Елементи анімації
line, = ax.plot([], [], 'b-', linewidth=2, label=r'$Y(x) = \frac{\cos(x^2)}{x}$')
point, = ax.plot([], [], 'ro', markersize=10, label='Поточна точка')
text_box = ax.text(0.5, np.max(y_full) * 0.9, '', 
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8),
                   fontsize=10)

# Вертикальна лінія для відстеження
vline = ax.axvline(x=0, color='red', linestyle='--', linewidth=1, alpha=0.5)

ax.legend(loc='upper right', fontsize=11)

# Функція ініціалізації
def init():
    line.set_data([], [])
    point.set_data([], [])
    vline.set_xdata([0])
    text_box.set_text('')
    return line, point, vline, text_box

# Функція анімації
def animate(frame):
    # Визначаємо поточну позицію на осі x
    current_x_limit = 0.1 + (frame / 100) * 4.9  # frame від 0 до 100
    
    # Вибираємо дані до поточної позиції
    mask = x_full <= current_x_limit
    x_current = x_full[mask]
    y_current = y_full[mask]
    
    # Оновлюємо лінію графіка
    line.set_data(x_current, y_current)
    
    # Оновлюємо поточну точку
    if len(x_current) > 0:
        current_x = x_current[-1]
        current_y = y_current[-1]
        point.set_data([current_x], [current_y])
        vline.set_xdata([current_x])
        
        # Оновлюємо текстове поле
        text_box.set_text(f'x = {current_x:.2f}\nY(x) = {current_y:.3f}')
    
    return line, point, vline, text_box

# Створення анімації
print("Створення анімації...")
anim = FuncAnimation(fig, animate, init_func=init, 
                     frames=100, interval=50, blit=True, repeat=True)

# Збереження анімації у GIF файл
print("Збереження анімації у файл 'animated_graph.gif'...")
try:
    writer = PillowWriter(fps=20)
    anim.save('animated_graph.gif', writer=writer, dpi=100)
    print("Анімацію успішно збережено у файл 'animated_graph.gif'")
except Exception as e:
    print(f"Помилка при збереженні: {e}")
    print("Спробуйте встановити Pillow: pip install Pillow")

# Додаткове збереження окремих кадрів
print("\nЗбереження статичного зображення...")
plt.savefig('animated_graph_static.png', dpi=300, bbox_inches='tight')
print("Статичне зображення збережено у файл 'animated_graph_static.png'")

# Відображення анімації
plt.show()

print("\nІнформація:")
print(f"Функція: Y(x) = cos(x²) / x")
print(f"Діапазон x: [0.1, 5]")
print(f"Кількість кадрів: 100")
print(f"Тривалість анімації: ~5 секунд")
print(f"\nФайли створено:")
print("  - animated_graph.gif (анімація)")
print("  - animated_graph_static.png (статичне зображення)")
