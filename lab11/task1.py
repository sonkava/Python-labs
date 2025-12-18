from tkinter import *
import tkinter.filedialog

current_file = None

def LoadFile(ev):
    global current_file
    fn = tkinter.filedialog.Open(root, filetypes=[('*.txt files', '.txt')]).show()
    if fn == '':
        return
    current_file = fn
    textbox.delete('1.0', 'end')
    textbox.insert('1.0', open(fn, 'rt', encoding='utf-8').read())

def SaveFile(ev):
    global current_file
    if current_file is None:
        # Якщо файл ще не був відкритий, пропонуємо вибрати місце збереження
        fn = tkinter.filedialog.asksaveasfilename(
            defaultextension='.txt',
            filetypes=[('*.txt files', '.txt')]
        )
        if fn == '':
            return
        current_file = fn
    
    # Зберігаємо вміст текстового поля у файл
    content = textbox.get('1.0', 'end-1c')
    with open(current_file, 'wt', encoding='utf-8') as f:
        f.write(content)
    
    root.title(f"Текстовий редактор - {current_file}")

root = Tk()
root.title("Текстовий редактор")

panelFrame = Frame(root, height=20, bg='blue')
textFrame = Frame(root, height=40, width=50)
panelFrame.pack(side='top', fill='x')
textFrame.pack(side='bottom', fill='both', expand=1)

textbox = Text(textFrame, font='Arial 12', wrap='word')
scrollbar = Scrollbar(textFrame)
scrollbar['command'] = textbox.yview
textbox['yscrollcommand'] = scrollbar.set
textbox.pack(side='left', fill='both', expand=1)
scrollbar.pack(side='right', fill='y')

loadBtn = Button(panelFrame, text='Open')
loadBtn.bind("<Button-1>", LoadFile)
loadBtn.place(x=10, y=1, width=40, height=20)

saveBtn = Button(panelFrame, text='Save')
saveBtn.bind("<Button-1>", SaveFile)
saveBtn.place(x=60, y=1, width=40, height=20)

root.mainloop()
