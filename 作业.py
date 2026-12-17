import tkinter as tk
top = tk.Tk()
top.title("复制工具")
label1 = tk.Label(top, text="请输入要复制的内容：")
label1.pack()
entry = tk.Entry(top)
entry.pack()
label2 = tk.Label(top,text="复制结果：")
label2.pack()
list = tk.Listbox(top)
list.pack()
def copy():
    content = entry.get()
    list.insert(0, content)
btn = tk.Button(top,text="复制",command=copy)
btn.pack()

top.mainloop()