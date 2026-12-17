import tkinter as tk
from tkinter import messagebox

def login():
    if entry_user.get() == "aaa" and entry_pwd.get() == "123":
        messagebox.showinfo("登录成功！", "欢迎使用本系统！")
    else:
        messagebox.showerror("登录失败", "用户名或密码错误！")

root = tk.Tk()
root.title("登录界面")
tk.Label(root,text="用户名:").pack()
entry_user = tk.Entry(root)
entry_user.pack()

tk.Label(root,text="密码:").pack()
entry_pwd = tk.Entry(root,show="*")
entry_pwd.pack()

tk.Button(root,text="登录",command=login).pack()
root.mainloop()