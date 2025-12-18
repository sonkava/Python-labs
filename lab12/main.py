from tkinter import *
from tkinter import colorchooser, messagebox

# Налаштування за замовчуванням для фігур
shape_settings = {
    'triangle': {'color': 'yellow', 'outline': 'white', 'size': 1.0},
    'rectangle': {'color': 'blue', 'outline': 'white', 'size': 1.0},
    'circle': {'color': 'green', 'outline': 'white', 'size': 1.0}
}

# Налаштування за замовчуванням для тексту
text_settings = {
    'triangle': {'color': 'blue', 'size': 14},
    'rectangle': {'color': 'black', 'size': 14},
    'circle': {'color': 'green', 'size': 14}
}

def triangle():
    canvas.coords(r, (0, 0, 0, 0))
    canvas.coords(c, (0, 0, 0, 0))
    settings = shape_settings['triangle']
    canvas.itemconfig(t, fill=settings['color'], outline=settings['outline'])
    size = settings['size']
    canvas.coords(t, (50*size, 200*size, 340*size, 200*size, 110*size, 60*size))
    
    txt_settings = text_settings['triangle']
    text.delete(1.0, END)
    text.insert(1.0, 'Зображення трикутника')
    text.tag_add('title', '1.0', '1.end')
    text.tag_config('title', font=('Times', txt_settings['size']), 
                   foreground=txt_settings['color'])

def rectangle():
    canvas.coords(t, (0, 0, 0, 0, 0, 0))
    canvas.coords(c, (0, 0, 0, 0))
    settings = shape_settings['rectangle']
    canvas.itemconfig(r, fill=settings['color'], outline=settings['outline'])
    size = settings['size']
    canvas.coords(r, (80*size, 50*size, 320*size, 200*size))
    
    txt_settings = text_settings['rectangle']
    text.delete(1.0, END)
    text.insert(1.0, 'Зображення прямокутника')
    text.tag_add('title', '1.0', '1.end')
    text.tag_config('title', font=('Times', txt_settings['size']), 
                   foreground=txt_settings['color'])

def circle():
    canvas.coords(t, (0, 0, 0, 0, 0, 0))
    canvas.coords(r, (0, 0, 0, 0))
    settings = shape_settings['circle']
    canvas.itemconfig(c, fill=settings['color'], outline=settings['outline'])
    size = settings['size']
    canvas.coords(c, (100*size, 75*size, 300*size, 225*size))
    
    txt_settings = text_settings['circle']
    text.delete(1.0, END)
    text.insert(1.0, 'Зображення кола')
    text.tag_add('title', '1.0', '1.end')
    text.tag_config('title', font=('Times', txt_settings['size']), 
                   foreground=txt_settings['color'])

def clear_canvas():
    canvas.coords(t, (0, 0, 0, 0, 0, 0))
    canvas.coords(r, (0, 0, 0, 0))
    canvas.coords(c, (0, 0, 0, 0))
    text.delete(1.0, END)
    text.insert(1.0, 'Полотно очищено')
    text.tag_add('title', '1.0', '1.end')
    text.tag_config('title', font=('Times', 14), foreground='red')

def setup_shapes():
    """Діалогове вікно для налаштування фігур"""
    settings_win = Toplevel(win)
    settings_win.title("Налаштування зображень")
    settings_win.geometry("400x350")
    
    Label(settings_win, text="Налаштування зображень", 
          font=('Arial', 14, 'bold')).pack(pady=10)
    
    # Трикутник
    frame_triangle = LabelFrame(settings_win, text="Трикутник", padx=10, pady=10)
    frame_triangle.pack(fill='x', padx=20, pady=5)
    
    Label(frame_triangle, text="Розмір:").grid(row=0, column=0, sticky='w')
    size_triangle = Scale(frame_triangle, from_=0.5, to=2.0, resolution=0.1, 
                         orient=HORIZONTAL, length=150)
    size_triangle.set(shape_settings['triangle']['size'])
    size_triangle.grid(row=0, column=1, padx=5)
    
    def choose_color_triangle():
        color = colorchooser.askcolor(title="Виберіть колір трикутника")
        if color[1]:
            shape_settings['triangle']['color'] = color[1]
            color_btn_triangle.config(bg=color[1])
    
    color_btn_triangle = Button(frame_triangle, text="Вибрати колір", 
                                command=choose_color_triangle,
                                bg=shape_settings['triangle']['color'])
    color_btn_triangle.grid(row=1, column=0, columnspan=2, pady=5)
    
    # Прямокутник
    frame_rectangle = LabelFrame(settings_win, text="Прямокутник", padx=10, pady=10)
    frame_rectangle.pack(fill='x', padx=20, pady=5)
    
    Label(frame_rectangle, text="Розмір:").grid(row=0, column=0, sticky='w')
    size_rectangle = Scale(frame_rectangle, from_=0.5, to=2.0, resolution=0.1, 
                          orient=HORIZONTAL, length=150)
    size_rectangle.set(shape_settings['rectangle']['size'])
    size_rectangle.grid(row=0, column=1, padx=5)
    
    def choose_color_rectangle():
        color = colorchooser.askcolor(title="Виберіть колір прямокутника")
        if color[1]:
            shape_settings['rectangle']['color'] = color[1]
            color_btn_rectangle.config(bg=color[1])
    
    color_btn_rectangle = Button(frame_rectangle, text="Вибрати колір", 
                                 command=choose_color_rectangle,
                                 bg=shape_settings['rectangle']['color'])
    color_btn_rectangle.grid(row=1, column=0, columnspan=2, pady=5)
    
    # Коло
    frame_circle = LabelFrame(settings_win, text="Коло", padx=10, pady=10)
    frame_circle.pack(fill='x', padx=20, pady=5)
    
    Label(frame_circle, text="Розмір:").grid(row=0, column=0, sticky='w')
    size_circle = Scale(frame_circle, from_=0.5, to=2.0, resolution=0.1, 
                       orient=HORIZONTAL, length=150)
    size_circle.set(shape_settings['circle']['size'])
    size_circle.grid(row=0, column=1, padx=5)
    
    def choose_color_circle():
        color = colorchooser.askcolor(title="Виберіть колір кола")
        if color[1]:
            shape_settings['circle']['color'] = color[1]
            color_btn_circle.config(bg=color[1])
    
    color_btn_circle = Button(frame_circle, text="Вибрати колір", 
                             command=choose_color_circle,
                             bg=shape_settings['circle']['color'])
    color_btn_circle.grid(row=1, column=0, columnspan=2, pady=5)
    
    def apply_settings():
        shape_settings['triangle']['size'] = size_triangle.get()
        shape_settings['rectangle']['size'] = size_rectangle.get()
        shape_settings['circle']['size'] = size_circle.get()
        messagebox.showinfo("Успіх", "Налаштування збережено!")
        settings_win.destroy()
    
    Button(settings_win, text="Застосувати", command=apply_settings, 
           width=15).pack(pady=10)

def setup_text():
    """Діалогове вікно для налаштування тексту"""
    text_win = Toplevel(win)
    text_win.title("Налаштування тексту")
    text_win.geometry("400x300")
    
    Label(text_win, text="Налаштування тексту", 
          font=('Arial', 14, 'bold')).pack(pady=10)
    
    # Трикутник
    frame_triangle = LabelFrame(text_win, text="Текст для трикутника", 
                               padx=10, pady=10)
    frame_triangle.pack(fill='x', padx=20, pady=5)
    
    Label(frame_triangle, text="Розмір шрифту:").grid(row=0, column=0, sticky='w')
    font_size_triangle = Scale(frame_triangle, from_=8, to=24, resolution=1, 
                              orient=HORIZONTAL, length=150)
    font_size_triangle.set(text_settings['triangle']['size'])
    font_size_triangle.grid(row=0, column=1, padx=5)
    
    def choose_text_color_triangle():
        color = colorchooser.askcolor(title="Виберіть колір тексту трикутника")
        if color[1]:
            text_settings['triangle']['color'] = color[1]
            text_color_btn_triangle.config(bg=color[1])
    
    text_color_btn_triangle = Button(frame_triangle, text="Вибрати колір", 
                                     command=choose_text_color_triangle,
                                     bg=text_settings['triangle']['color'])
    text_color_btn_triangle.grid(row=1, column=0, columnspan=2, pady=5)
    
    # Прямокутник
    frame_rectangle = LabelFrame(text_win, text="Текст для прямокутника", 
                                padx=10, pady=10)
    frame_rectangle.pack(fill='x', padx=20, pady=5)
    
    Label(frame_rectangle, text="Розмір шрифту:").grid(row=0, column=0, sticky='w')
    font_size_rectangle = Scale(frame_rectangle, from_=8, to=24, resolution=1, 
                               orient=HORIZONTAL, length=150)
    font_size_rectangle.set(text_settings['rectangle']['size'])
    font_size_rectangle.grid(row=0, column=1, padx=5)
    
    def choose_text_color_rectangle():
        color = colorchooser.askcolor(title="Виберіть колір тексту прямокутника")
        if color[1]:
            text_settings['rectangle']['color'] = color[1]
            text_color_btn_rectangle.config(bg=color[1])
    
    text_color_btn_rectangle = Button(frame_rectangle, text="Вибрати колір", 
                                      command=choose_text_color_rectangle,
                                      bg=text_settings['rectangle']['color'])
    text_color_btn_rectangle.grid(row=1, column=0, columnspan=2, pady=5)
    
    # Коло
    frame_circle = LabelFrame(text_win, text="Текст для кола", padx=10, pady=10)
    frame_circle.pack(fill='x', padx=20, pady=5)
    
    Label(frame_circle, text="Розмір шрифту:").grid(row=0, column=0, sticky='w')
    font_size_circle = Scale(frame_circle, from_=8, to=24, resolution=1, 
                            orient=HORIZONTAL, length=150)
    font_size_circle.set(text_settings['circle']['size'])
    font_size_circle.grid(row=0, column=1, padx=5)
    
    def choose_text_color_circle():
        color = colorchooser.askcolor(title="Виберіть колір тексту кола")
        if color[1]:
            text_settings['circle']['color'] = color[1]
            text_color_btn_circle.config(bg=color[1])
    
    text_color_btn_circle = Button(frame_circle, text="Вибрати колір", 
                                   command=choose_text_color_circle,
                                   bg=text_settings['circle']['color'])
    text_color_btn_circle.grid(row=1, column=0, columnspan=2, pady=5)
    
    def apply_text_settings():
        text_settings['triangle']['size'] = font_size_triangle.get()
        text_settings['rectangle']['size'] = font_size_rectangle.get()
        text_settings['circle']['size'] = font_size_circle.get()
        messagebox.showinfo("Успіх", "Налаштування тексту збережено!")
        text_win.destroy()
    
    Button(text_win, text="Застосувати", command=apply_text_settings, 
           width=15).pack(pady=10)

# Головне вікно
win = Tk()
win.title("Малювання фігур з налаштуваннями")

# Створення головного меню
menubar = Menu(win)
win.config(menu=menubar)

# Меню "Налаштування"
settings_menu = Menu(menubar, tearoff=0)
menubar.add_cascade(label="Налаштування", menu=settings_menu)
settings_menu.add_command(label="Налаштування зображень", command=setup_shapes)
settings_menu.add_command(label="Налаштування тексту", command=setup_text)
settings_menu.add_separator()
settings_menu.add_command(label="Вихід", command=win.quit)

# Кнопки для фігур
b_triangle = Button(text="Трикутник", width=15, command=triangle)
b_rectangle = Button(text="Прямокутник", width=15, command=rectangle)
b_circle = Button(text="Коло", width=15, command=circle)
b_clear = Button(text="Очистити", width=15, command=clear_canvas)

# Canvas і текстове поле
canvas = Canvas(width=400, height=300, bg='#fff')
text = Text(width=55, height=5, bg='#fff', wrap=WORD)

# Створення фігур
t = canvas.create_polygon(0, 0, 0, 0, 0, 0)
r = canvas.create_rectangle(0, 0, 0, 0)
c = canvas.create_oval(0, 0, 0, 0)

# Розміщення елементів
b_triangle.grid(row=0, column=0, padx=5, pady=2)
b_rectangle.grid(row=1, column=0, padx=5, pady=2)
b_circle.grid(row=2, column=0, padx=5, pady=2)
b_clear.grid(row=3, column=0, padx=5, pady=2)
canvas.grid(row=0, column=1, rowspan=10, padx=5, pady=5)
text.grid(row=11, column=1, rowspan=3, padx=5, pady=5)

win.mainloop()
