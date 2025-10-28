import tkinter as tk
global root
def btncbse_click():
    global root
    root.destroy()
def main():
        global root
        root=tk.Tk()
        lb1=tk.Label(root,text="click the buttone to close the window")
        lb1.pack(padx="20",pady="20")
        btn=tk.Button(root,text="close",command=btncbse_click)
        btn.pack()
        root.mainloop()
main()
