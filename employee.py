from tkinter import Toplevel, Label


class employeeClass:
    def __init__(self, root):
        self.root = root
        self.root.title('Employee')
        Label(self.root, text='Employee Module (placeholder)').pack(padx=20, pady=20)
